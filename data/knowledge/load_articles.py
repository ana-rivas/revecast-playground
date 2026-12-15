"""
Load the enrollment knowledge base articles into a Salesforce org.

Usage:  python3 data/knowledge/load_articles.py <org-alias> [--dry-run]

Steps (all through the sf CLI, so the org's own sign-in is used):
  1. Stop if any article with the same URL name already exists (no duplicates).
  2. Insert all articles as drafts (Knowledge__kav), one composite call, all or none.
     The Internal App channel is always on in Lightning Knowledge (not settable).
  3. Add Topics data category selections.
  4. Publish the articles that have no review note; the rest stay as drafts.
Requires: DATA_Knowledge_Manage and the Knowledge User checkbox on the running user.
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES  # noqa: E402

API = "v68.0"
RECORD_TYPES = {"staff": "Staff_Procedure", "faq": "Student_Family_FAQ"}


def sf(args):
    """Run an sf CLI command with --json and return the parsed result."""
    out = subprocess.run(["sf"] + args + ["--json"], capture_output=True, text=True)
    data = json.loads(out.stdout or "{}")
    if data.get("status", 1) != 0:
        raise SystemExit("sf failed: " + json.dumps(data)[:2000])
    return data.get("result")


def query(org, soql):
    return sf(["data", "query", "-o", org, "--query", soql])["records"]


def rest_post(org, path, body):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(body, handle)
        name = handle.name
    try:
        out = subprocess.run(["sf", "api", "request", "rest", path, "--method", "POST",
                              "--body", "@" + name, "-o", org], capture_output=True, text=True)
    finally:
        os.unlink(name)
    try:
        return json.loads(out.stdout)
    except ValueError:
        raise SystemExit("REST call failed: " + out.stdout[:1500] + out.stderr[:1500])


def check_results(label, results):
    failures = [r for r in results if not r.get("success")]
    if failures:
        raise SystemExit(label + " failed: " + json.dumps(failures)[:2000])


def main():
    org = sys.argv[1]
    dry_run = "--dry-run" in sys.argv
    urls = [a["url"].lower() for a in ARTICLES]
    if len(set(urls)) != len(urls):
        raise SystemExit("Duplicate URL names in articles.py")

    url_list = ",".join("'" + u + "'" for u in urls)
    existing = query(org, "SELECT Id, UrlName FROM Knowledge__kav WHERE UrlName IN (" + url_list + ")")
    if existing:
        raise SystemExit("Already in the org, nothing loaded: " + ", ".join(r["UrlName"] for r in existing))

    rt_rows = query(org, "SELECT Id, DeveloperName FROM RecordType WHERE SobjectType = 'Knowledge__kav'")
    rt_ids = {r["DeveloperName"]: r["Id"] for r in rt_rows}

    records = []
    for art in ARTICLES:
        is_faq = art["type"] == "faq"
        records.append({
            "attributes": {"type": "Knowledge__kav"},
            "RecordTypeId": rt_ids[RECORD_TYPES[art["type"]]],
            "Language": "en_US",
            "Title": art["title"],
            "UrlName": art["url"].lower(),
            "Summary": art["summary"],
            "Answer__c": art["html"],
            "Keywords__c": art["keywords"],
            "Review_Note__c": art["review"],
            "IsVisibleInCsp": is_faq,
            "IsVisibleInPrm": False,
            "IsVisibleInPkb": False,
        })
    print("Prepared", len(records), "articles;",
          sum(1 for a in ARTICLES if not a["review"]), "to publish,",
          sum(1 for a in ARTICLES if a["review"]), "to leave as drafts")
    if dry_run:
        return

    inserted = rest_post(org, "/services/data/" + API + "/composite/sobjects",
                         {"allOrNone": True, "records": records})
    check_results("Article insert", inserted)
    version_ids = [r["id"] for r in inserted]
    by_url = {}
    id_list = ",".join("'" + i + "'" for i in version_ids)
    for row in query(org, "SELECT Id, KnowledgeArticleId, UrlName FROM Knowledge__kav WHERE Id IN (" + id_list + ")"):
        by_url[row["UrlName"]] = row

    selections = []
    for art in ARTICLES:
        for category in art["categories"]:
            selections.append({"attributes": {"type": "Knowledge__DataCategorySelection"},
                               "ParentId": by_url[art["url"].lower()]["Id"],
                               "DataCategoryGroupName": "Topics",
                               "DataCategoryName": category})
    for start in range(0, len(selections), 200):
        result = rest_post(org, "/services/data/" + API + "/composite/sobjects",
                           {"allOrNone": True, "records": selections[start:start + 200]})
        check_results("Category insert", result)
    print("Added", len(selections), "category selections")

    to_publish = [by_url[a["url"].lower()]["KnowledgeArticleId"] for a in ARTICLES if not a["review"]]
    apex = ("List<String> ids = new List<String>{" + ",".join("'" + i + "'" for i in to_publish) + "};\n"
            "for (String articleId : ids) {\n"
            "    KbManagement.PublishingService.publishArticle(articleId, true);\n"
            "}\n"
            "System.debug('Published ' + ids.size());\n")
    with tempfile.NamedTemporaryFile("w", suffix=".apex", delete=False) as handle:
        handle.write(apex)
        name = handle.name
    try:
        result = sf(["apex", "run", "-o", org, "--file", name])
    finally:
        os.unlink(name)
    if not result.get("success"):
        raise SystemExit("Publish failed: " + json.dumps(result)[:2000])
    print("Published", len(to_publish), "articles")


if __name__ == "__main__":
    main()
