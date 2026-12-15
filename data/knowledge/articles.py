"""
Enrollment knowledge base: the 19 articles from "Knowledge Base Articles.pdf"
(revision dates September 2025).

Each article:
  key        short id used by the loader
  type       "staff" (Staff Procedure, internal only) or "faq" (Student and
             Family FAQ, internal + portal)
  title, url, summary, keywords, categories (Topics data category names)
  html       body for Answer__c
  review     None -> publish; text -> load as a draft with this Review_Note__c

Decision 2026-12-15 (Ana Rivas): articles that disagree with the
Best & Standard Practices document are loaded as drafts with a review note.
"""

HELP = ('<h3>Contact &amp; Support</h3><p>Need additional help? Email our team at '
        '<a href="mailto:help@myschool.org">help@myschool.org</a>. We’re happy to help!</p>')


def help_block(text=None):
    """Closing contact block; text overrides the default wording."""
    if text is None:
        return HELP
    return '<h3>Contact &amp; Support</h3><p>' + text + '</p>'


ARTICLES = [
    # ------------------------------------------------------------------ staff
    dict(
        key="email-details", type="staff",
        title="How do I check the details of emails sent to students and families?",
        url="check-emails-sent-to-students-and-families",
        summary="How staff view the contents of emails sent to students and families in Genius, "
                "including bulk emails such as newsletters, progress reports and reminders.",
        keywords="email details, bulk email, student communication, progress report, newsletter, Genius",
        categories=["Communication", "Staff"],
        html="""<p>This article explains how staff can view the contents of emails sent to students and families in Genius, including bulk communications such as newsletters, progress reports and reminders.</p>
<h3>Step-by-step instructions</h3>
<ol>
<li>Log in to Genius and open the student’s profile page.</li>
<li>Click <b>View Communication</b>.</li>
<li>The most recent email appears at the top of the list.</li>
<li>Look for messages with a category of <b>BulkEmail</b>.</li>
<li>Click <b>View</b> in the leftmost column to open and review the email.</li>
</ol>
<p><b>Note:</b> If the email relates to a different call type (for example Student Engagement or Re-Enrollment), follow the call tool rubric for that call type instead.</p>
<p><b>Note:</b> Emails are listed newest first.</p>""" + HELP,
        review=None),
    dict(
        key="iready-results", type="staff",
        title="How do I check a student’s i-Ready test results?",
        url="check-student-i-ready-test-results",
        summary="How staff look up a student’s i-Ready results and share them with the family by phone.",
        keywords="i-Ready, test results, scores, assessment, student performance, lookup",
        categories=["Testing", "Academics", "Staff"],
        html="""<p>This article explains how staff can look up i-Ready test results and share them with families over the phone.</p>
<h3>Step-by-step instructions</h3>
<ol>
<li>Open the <b>i-Ready Scores</b> sheet.</li>
<li>Check the <b>Combined</b> tab. The date and time of the last update are in row one.</li>
<li>If the student recently completed i-Ready and the scores are not on the sheet yet, ask a lead to retrieve them for you.</li>
<li>Share the results with the family.</li>
</ol>
<p><b>Note:</b> Families do not have direct access to i-Ready scores, so staff look them up and share them as needed.</p>""" + HELP,
        review=None),
    dict(
        key="unblock-student", type="staff",
        title="How do I unblock a student who is locked out of their classes?",
        url="unblock-student-locked-out-of-classes",
        summary="Why students are blocked from their classes and how staff help them regain access after "
                "reviewing academic expectations.",
        keywords="student blocked, locked out, unblock student, inactivity, engagement, Genius",
        categories=["Academics", "Student_Services_Support", "Staff"],
        html="""<p>This article explains why students may be blocked from their classes and how staff can help them regain access after reviewing academic expectations.</p>
<h3>1. Find the reason for the block</h3>
<ul>
<li><b>Arizona (AZ) students:</b> blocked after 7 or more days of inactivity.</li>
<li><b>Washington (WA) students:</b> blocked for lack of successful two-way communication with teachers for 3 or more weeks.</li>
</ul>
<h3>2. Review academic expectations with the student</h3>
<p>Confirm the student understands the expectations and will take the steps needed to re-engage with their teachers.</p>
<h3>3. Take re-engagement steps</h3>
<p><b>AZ students</b></p>
<ol>
<li>Confirm the student will log in and contact their teacher the same day.</li>
<li>Once confirmed, unblock the student in Genius.</li>
</ol>
<p><b>WA students</b></p>
<ol>
<li>Confirm the student will send Google Chat messages to at least two teachers before the call ends.</li>
<li>This makes sure they start re-engaging with their teachers.</li>
<li>Once confirmed, unblock the student in Genius.</li>
</ol>
<h3>4. Follow the documented procedure</h3>
<p>Use the official <b>Unblock Student Procedure</b> document so every step is followed.</p>
<h3>Helpful tips</h3>
<ul>
<li>Always confirm the student has committed to the required steps before unblocking.</li>
<li>Blocking is used to encourage academic engagement and is not punitive.</li>
</ul>""" + HELP,
        review="Washington rule differs from the Best & Standard Practices document (Blocked Students): "
               "it says WA students are DROPPED for 0% activity for the month and their Choice Transfer "
               "is rescinded, not blocked after 3+ weeks without two-way teacher contact. Confirm the "
               "current WA rule and update section 1 and the WA steps before publishing."),
    dict(
        key="application-hold", type="staff",
        title="What does it mean when a student’s application is on Hold status?",
        url="student-application-on-hold-status",
        summary="Why an application is placed on Hold (previous expulsion or IEP), what happens while records "
                "are collected, and what to tell families.",
        keywords="application on hold, IEP, expulsion, behavioral records, student records, admissions process",
        categories=["Enrollment_Admissions", "Records", "Staff"],
        html="""<p>This article explains why a student’s application may be placed on Hold and what happens while we wait for educational records or behavioral documentation.</p>
<h3>Why an application is on Hold</h3>
<ul>
<li>Applications are placed on Hold when a student has a previous expulsion or an IEP (Individualized Education Program).</li>
<li>The status means the collection and review of the relevant documents is pending.</li>
</ul>
<h3>What happens during Hold status</h3>
<ul>
<li>All communication with the family pauses.</li>
<li>The Records team contacts the student’s previous school for the documents.</li>
<li>Once received, the documents go to Academics for final review.</li>
</ul>
<h3>Timeline</h3>
<p>This can take from a few weeks to a few months, depending on when the records arrive.</p>
<h3>What to tell families</h3>
<p>Use this script when a family calls to check on the application:</p>
<blockquote>“We are awaiting your student’s educational records at this time. This can be lengthy, but we will follow up once everything has been received and fully processed.”</blockquote>
<p>Do not promise a timeline or share the reason for the Hold.</p>
<h3>Special note</h3>
<p>If Hold was selected in error, the previous school must still be contacted to confirm the student was not previously expelled and does not have an IEP.</p>
<h3>Helpful tips</h3>
<ul>
<li>Keep communication brief and consistent with the script.</li>
<li>The Hold status makes sure the student’s records are fully reviewed before the application moves forward.</li>
</ul>""" + HELP,
        review=None),

    # -------------------------------------------------------------- external
    dict(
        key="records-request", type="faq",
        title="How do I request student transcripts or records?",
        url="request-student-transcripts-or-records",
        summary="How parents, guardians, students and other schools request transcripts or student records, "
                "and how long it takes.",
        keywords="transcripts, student records, records request, Family Records Request Link, "
                 "School Records Request Link, permission slips, guardian request, academic standing",
        categories=["Records", "Student_Services_Support", "Communication"],
        html="""<p>This article explains how parents, guardians, students and schools can request transcripts or other student records, how long it takes, and what can be requested.</p>
<h3>Requesting records as a parent or guardian</h3>
<ol>
<li>Go to your school’s landing page and scroll to the bottom.</li>
<li>Click the <b>Family Records Request Link</b>. If you prefer, ask our support team to email the link to you.</li>
<li>Complete the form.</li>
<li>Upload any documents you need the school to complete (for example Social Security, benefits, insurance paperwork or work permits).</li>
</ol>
<p><b>Important reminders</b></p>
<ul>
<li>Students under 18 cannot request records themselves. A listed parent or guardian must complete the request.</li>
<li>We can only send the request link to a guardian email address already on file.</li>
</ul>
<h3>Requesting records as another school</h3>
<ol>
<li>Go to the bottom of the school’s landing page.</li>
<li>Click the <b>School Records Request Link</b>.</li>
<li>Fill out the form to request the records you need.</li>
</ol>
<h3>Permission slips for events at another school</h3>
<ul>
<li>Send pre-filled permission slips (for example for prom or homecoming) to <a href="mailto:help@myschool.org">help@myschool.org</a>.</li>
<li>Records staff review the student’s current academic standing before signing.</li>
<li>Students who are failing courses, behind pace or not active may not be approved, so we encourage them to get back on track as soon as possible.</li>
</ul>
<h3>Processing time</h3>
<p>Record requests are processed within 10 business days.</p>""" + HELP,
        review=None),
    dict(
        key="teacher-contact", type="faq",
        title="How do I find my teacher’s contact information and class details?",
        url="find-teacher-contact-information-and-class-details",
        summary="Where to find teacher contact details, book office hours and open class resources on the "
                "mySchool dashboard.",
        keywords="teacher contact, class information, Email Me button, Contact Me button, office hours, "
                 "Live Lessons, mySchool, course information",
        categories=["Staff", "Technology_Platforms", "Academics"],
        html="""<p>This article explains where students and families can find teacher contact information, request office hours, and open other class details on the mySchool dashboard.</p>
<h3>Finding teacher contact information</h3>
<ol>
<li>Log in to your mySchool dashboard.</li>
<li>Go to the <b>Course Information</b> tab to see teacher details for each class.</li>
<li>Open the class landing page. Teacher contact information is usually near the top; use the <b>Email Me</b> or <b>Contact Me</b> buttons to reach your teacher.</li>
<li>You can also use the <b>Contacts</b> tab to see all your teachers and their contact details in one place.</li>
</ol>
<p><b>Tip:</b> If you don’t see your teacher’s contact information right away, scroll to the bottom of the class landing page. The <b>Email Me</b> and <b>Contact Me</b> buttons are above the assignment list.</p>
<h3>Requesting time with a teacher</h3>
<p>Use the <b>Sign Up for Office Hours</b> button on your class landing page.</p>
<h3>Other class resources</h3>
<p>The class landing page also has:</p>
<ul>
<li>A button to join <b>Live Lessons</b></li>
<li>The <b>Academic Integrity Policy</b></li>
<li>Any <b>Additional Resources</b> from your teacher</li>
</ul>""" + HELP,
        review=None),
    dict(
        key="check-grades", type="faq",
        title="How do I check my grades?",
        url="check-my-grades",
        summary="How students and families view grades in the Gradebook tab of the student and parent dashboards.",
        keywords="grades, gradebook, student dashboard, parent dashboard, view details, term filter",
        categories=["Academics", "Technology_Platforms"],
        html="""<p>This article explains how students and families can view grades in the <b>Gradebook</b> tab of the student and parent dashboards.</p>
<h3>Step-by-step instructions</h3>
<ol>
<li>Log in to the student or parent dashboard.</li>
<li>Click the <b>Gradebook</b> tab.</li>
<li>All courses taken with us are shown by default.</li>
<li>For more detail on a class, click <b>View More Details</b> to the right of the course name.</li>
<li>To filter by semester or year, use the term filter in the top right corner.</li>
</ol>
<p><b>Tip:</b> For assignment-level grades in one class, use <b>View More Details</b>.</p>""" + HELP,
        review=None),
    dict(
        key="track-pacing", type="faq",
        title="How do I track my pacing?",
        url="track-my-pacing",
        summary="How students and families check pacing with the Suggested Pacing and Calendar tabs.",
        keywords="suggested pacing, calendar, assignments, on pace, behind, ahead, dashboard",
        categories=["Academics", "Communication"],
        html="""<p>This article explains how students and families can check pacing with the <b>Suggested Pacing</b> and <b>Calendar</b> tabs.</p>
<h3>Suggested Pacing tab</h3>
<ol>
<li>Log in to the mySchool dashboard.</li>
<li>Click the <b>Suggested Pacing</b> tab. The Orientation class shows by default.</li>
<li>Use the <b>Go To Course</b> dropdown to see pacing for other classes.</li>
<li>Review the pacing for each week:
<ul>
<li><b>Original Assignments:</b> assignments scheduled for that week.</li>
<li><b>Extra Assignments:</b> shows whether the student is behind (+), on pace (0) or ahead (–).</li>
<li><b>Total Assignments:</b> the adjusted number of assignments needed to get back on pace.</li>
</ul></li>
</ol>
<h3>Calendar tab</h3>
<ol>
<li>Log in to the mySchool dashboard.</li>
<li>Click the <b>Calendar</b> tab to see daily assignments across all classes.</li>
<li>Click an assignment for details and a direct link to the course.</li>
<li>Students can also add personal events to their calendar.</li>
</ol>
<p><b>Note:</b> The Calendar does not show behind or ahead status, but completing every assignment listed each day keeps the student on pace.</p>""" + HELP,
        review=None),
    dict(
        key="finish-early", type="faq",
        title="What happens if I finish my classes early?",
        url="finish-classes-early",
        summary="The early grade-out process, eligibility requirements and deadlines for adding classes.",
        keywords="early grade-out, finish classes early, add classes, semester deadlines, Washington eligibility",
        categories=["Academics"],
        html="""<p>This article explains the early grade-out process, eligibility requirements and important deadlines.</p>
<h3>Early grade-out process</h3>
<ol>
<li>Contact your teacher to request early grading.</li>
<li>Your teacher will check whether you meet the eligibility criteria:
<ul>
<li>Overall grade of C or better</li>
<li>Most assignments graded B or higher</li>
<li>Both i-Ready assessments completed</li>
<li>No outstanding CBAs or academic integrity concerns</li>
</ul></li>
</ol>
<p><b>Note:</b> Grade-outs are usually available starting two weeks before the end of the semester.</p>
<h3>Adding new classes</h3>
<ul>
<li>Students who finish early may add new classes.</li>
<li>The last day to add classes is usually four weeks before the semester ends.</li>
</ul>""" + HELP,
        review="Differs from the Best & Standard Practices document (Early Grade Out / Finished Classes "
               "Early): it requires a B in the class (not an overall C with most assignments at B), says "
               "Washington students are NOT eligible for early grade-out, and says advisors should not "
               "guarantee added classes (students ask their teacher or Scheduling). Update the criteria, "
               "add the WA rule and soften the 'may add new classes' wording before publishing."),
    dict(
        key="credits-graduation", type="faq",
        title="How do I check my earned credits and graduation progress?",
        url="check-earned-credits-and-graduation-progress",
        summary="How to track earned credits, GPA and graduation progress in the Academic Progress tab.",
        keywords="academic progress, earned credits, graduation progress, GPA, weighted GPA, course history, credit summary",
        categories=["Academics"],
        html="""<p>This article explains how to track earned credits, GPA and graduation progress in the <b>Academic Progress</b> tab.</p>
<h3>Step-by-step instructions</h3>
<ol>
<li>Log in to the mySchool dashboard.</li>
<li>Click the <b>Academic Progress</b> tab.</li>
<li>Review these sections:
<ul>
<li><b>Graduation Progress:</b> expected graduation date, state of graduation, GPA, and weighted GPA (AP and Dual Credit only).</li>
<li><b>Student Course History:</b> past courses with term, grade, credits earned and final grades.</li>
<li><b>Summary:</b> credits needed, attempted, earned, planned, current and missing, by department.</li>
<li><b>Academic Snapshot:</b> current classes, teachers, grades, assignments completed and last login.</li>
</ul></li>
</ol>
<p><b>Note:</b> Unsubmitted assignments count as zero until they are completed.</p>""" + HELP,
        review=None),
    dict(
        key="login-activity", type="faq",
        title="How do I see my student’s login activity?",
        url="see-student-login-activity",
        summary="How to track student activity and time logged in using the Student Activity tab.",
        keywords="student activity, login time, attendance, engagement, dashboard, filter tool",
        categories=["Student_Services_Support", "Technology_Platforms"],
        html="""<p>This article explains how to track student activity and login time with the <b>Student Activity</b> tab.</p>
<h3>Step-by-step instructions</h3>
<ol>
<li>Log in to the mySchool dashboard.</li>
<li>Click the <b>Student Activity</b> tab. It shows the last week of activity across all classes by default.</li>
<li>Use the filters to change the time period or dates, or to show one class or all classes.</li>
<li>Review the results:
<ul>
<li><b>Date:</b> the day the activity happened</li>
<li><b>Class columns:</b> time logged into each class</li>
<li><b>Total / Grand Total:</b> combined time for the selected classes</li>
</ul></li>
</ol>
<p><b>Note:</b> Activity measures time logged into a class, not the work completed.</p>""" + HELP,
        review=None),
    dict(
        key="login-help", type="faq",
        title="How do I fix login issues or reset my password?",
        url="fix-login-issues-or-reset-password",
        summary="Troubleshooting login issues for the mySchool dashboard, i-Ready and Zoom, and how to get a "
                "password reset.",
        keywords="login issues, password help, mySchool login, i-Ready login, Zoom login, Chrome sync, "
                 "school account, troubleshooting",
        categories=["Technology_Platforms", "Communication"],
        html="""<p>This article helps students, parents and guardians fix common login issues for the mySchool dashboard, i-Ready and Zoom, and explains how to get a password reset.</p>
<h3>Step 1: Make sure you are logged in to Google</h3>
<ol>
<li>Open Google Chrome (make sure it is installed and up to date).</li>
<li>Click the profile icon in the top-right corner of the browser, next to the three vertical dots.</li>
<li>Check the email listed under the profile. If it ends in <b>@myschool.com</b>, you are logged into your school account. If not, you are logged into a personal account.</li>
<li>If needed:
<ul>
<li>Click your school account to switch.</li>
<li>If it isn’t listed, click <b>+ Add</b> and log in with your school credentials.</li>
<li>If no account is signed in, click <b>Turn on sync…</b> and log in with the credentials from your welcome email.</li>
</ul></li>
</ol>
<p><b>Tip:</b> If you don’t have your welcome email, ask us to resend it. You can also watch the <b>New Sign Into Chrome</b> video.</p>
<h3>Step 2: Basic login troubleshooting</h3>
<ul>
<li>Double-check the email address and password.</li>
<li>Make sure Sync is turned on. If you get logged out when opening the mySchool dashboard, i-Ready or Zoom, Sync is probably off.</li>
<li>For Zoom, go directly to <a href="https://ssi.zoom.us">ssi.zoom.us</a>.</li>
<li>Update Google Chrome.</li>
<li>Clear your cache and cookies.</li>
<li>Turn off pop-up blockers.</li>
<li>Try an Incognito tab.</li>
<li>Restart your computer.</li>
</ul>
<h3>Password resets</h3>
<p>If you have forgotten your password or need help resetting it, email <a href="mailto:help@myschool.org">help@myschool.org</a> and we will help you reset it securely.</p>""" + HELP,
        review="Step 1 says the school account ends in @myschool.com; every other source (support email, "
               "staff accounts, Best & Standard Practices) uses myschool.org. Confirm the student Google "
               "account domain and correct Step 1 before publishing."),
    dict(
        key="dashboard-outage", type="faq",
        title="What should I do if the mySchool dashboard or classes are loading slowly or not working?",
        url="mySchool-dashboard-or-classes-slow-or-not-working",
        summary="What to do when the mySchool dashboard is slow or down or classes won’t open, and how to "
                "tell a school-wide outage from a single-account issue.",
        keywords="mySchool dashboard, dashboard not working, classes not loading, system outage, slow dashboard, "
                 "help ticket, login issues",
        categories=["Technology_Platforms"],
        html="""<p>This article explains what to do if the mySchool dashboard is loading slowly or stops working, or classes won’t open, and how to tell whether the issue affects many students or one account.</p>
<h3>Step 1: Check for a school-wide outage</h3>
<ol>
<li>Staff will review the Outage Notification chat to see if a system-wide issue has been reported.</li>
<li>If an outage is reported:
<ul>
<li>Thank the caller for letting us know.</li>
<li>Explain that there is a school-wide outage and our technology teams are already working on it.</li>
<li>Share the estimated resolution time if one is available.</li>
<li>If there is no timeframe, advise the family to check every hour and call back if the issue continues after a couple of hours.</li>
</ul></li>
</ol>
<h3>Step 2: If no outage is reported</h3>
<ol>
<li>Collect as many details as possible about what the student is experiencing.</li>
<li>Submit a help ticket with this information so the technology team can investigate.</li>
<li>Thank the caller for reporting the issue and let them know it has been escalated.</li>
<li>Recommend they try logging in again every hour.</li>
<li>If the issue continues after a few hours, advise them to call back for an update.</li>
</ol>
<h3>Helpful tips</h3>
<ul>
<li>If an outage is confirmed, updates are shared with staff in the Outage Notification chat.</li>
<li>Encourage families to be patient during outages, as fixes can take time.</li>
</ul>""" + HELP,
        review="Marked external, but the steps are written for staff on a call (\"Staff will review the "
               "Outage Notification chat\", \"Thank the caller\"). Either rewrite it for families (check "
               "back hourly, contact help@myschool.org with details) or change it to a Staff Procedure "
               "and turn off the portal channel before publishing."),
    dict(
        key="class-trouble", type="faq",
        title="What should I do if I’m having trouble with a class?",
        url="trouble-with-a-class",
        summary="How students and parents get help with a class, including where to find the teacher’s "
                "contact information on the mySchool dashboard.",
        keywords="coursework problems, class issues, teacher contact, submitting assignments, mySchool dashboard, finding teacher",
        categories=["Academics", "Staff", "Technology_Platforms"],
        html="""<p>This article explains how students and parents can get help when a student is having trouble with a class.</p>
<p>If you have a problem with a specific class – such as assignments not working, trouble opening materials, or questions about grading – your teacher is the best person to help.</p>
<h3>How to contact your teacher</h3>
<p>Your teacher’s contact information is in several places on the mySchool dashboard:</p>
<ul>
<li>On the class landing page (use the <b>Email Me</b> or <b>Contact Me</b> buttons)</li>
<li>In the <b>Course Information</b> tab</li>
<li>In the <b>Contacts</b> tab, which lists all your teachers</li>
</ul>
<p>Send your teacher a message explaining the problem.</p>
<h3>Helpful tips</h3>
<ul>
<li>Contacting your teacher directly is the fastest way to get help with class-specific issues.</li>
<li>If you can’t find your teacher’s information, check all three places above.</li>
</ul>""" + help_block('If you cannot reach your teacher or still need help, email us at '
                     '<a href="mailto:help@myschool.org">help@myschool.org</a>. We’re happy to support you.'),
        review=None),
    dict(
        key="retention", type="faq",
        title="Will my student be retained in the same grade?",
        url="will-my-student-be-retained-in-the-same-grade",
        summary="How grade retention works for grades K–8 (parent request, i-Ready guidance) and why high "
                "school students are never retained.",
        keywords="academic failure, grade retention, i-Ready, K-8, high school credits, grade progression",
        categories=["Academics", "Testing"],
        html="""<p>Families sometimes worry about whether a struggling student will be retained in the same grade. Retention works differently for grades K–8 and for high school (grades 9–12).</p>
<h3>Retention in grades K–8</h3>
<ul>
<li>Students in kindergarten through 8th grade are usually only retained at a parent’s request.</li>
<li>If you are unsure whether your student is ready for the next grade, we recommend the i-Ready diagnostic test. It measures reading and math skills and gives a clear picture of your student’s progress.</li>
<li>If the results show your student is struggling in specific areas, i-Ready’s companion courses can help strengthen those skills before the next grade.</li>
</ul>
<h3>Retention in high school (grades 9–12)</h3>
<ul>
<li>High school students are never retained in the same grade level.</li>
<li>Progression is based on credit completion, not repeating a grade.</li>
<li>Example: if a 9th grader does not pass two classes, they are still a 10th grader the next year, but they need to retake the two 9th-grade classes.</li>
<li>In high school, grade level is based on age and expected graduation year rather than course completion.</li>
</ul>
<h3>Helpful tips</h3>
<ul>
<li>K–8: parent requests and diagnostic results guide retention decisions.</li>
<li>High school: the focus is on credit recovery, not repeating a grade.</li>
</ul>""" + help_block('If you have questions about your student’s academic standing or grade progression, '
                     'contact your advisor or email us at <a href="mailto:help@myschool.org">help@myschool.org</a>.'),
        review=None),
    dict(
        key="blocked-classes", type="faq",
        title="Why are my student’s classes blocked?",
        url="why-are-my-students-classes-blocked",
        summary="Why a student’s classes can be blocked on the mySchool dashboard (truancy or academic "
                "progress) and how families get support.",
        keywords="blocked classes, class hold, academic progress, truancy, mySchool dashboard, parent support",
        categories=["Academics", "Student_Services_Support"],
        html="""<p>If a student’s classes are blocked on the mySchool dashboard, it is usually because of truancy or academic progress concerns. This article explains why classes may be blocked and how parents and guardians can get support.</p>
<h3>What to do if classes are blocked</h3>
<ol>
<li>Contact a parent or guardian to discuss the issue.</li>
<li>Evaluate potential causes for the student’s lack of progress in the class.</li>
<li>Schedule a conversation with our support team to discuss next steps and options for helping the student get back on track.</li>
</ol>
<p><b>Tip:</b> Student success is our priority. We encourage families to reach out as soon as possible to resolve blocked classes.</p>
<h3>Contact information</h3>
<ul>
<li>Arizona families: call 602-641-8220</li>
<li>Colorado families: call 720-713-1916</li>
</ul>""" + HELP,
        review="(1) The steps are written for staff (\"Contact a parent or guardian\", \"Evaluate potential "
               "causes\"); rewrite them for families (for example: contact us, review expectations with an "
               "advisor, log in and contact the teacher the same day). (2) Phone numbers 602-641-8220 and "
               "720-713-1916 differ from the support lines in Best & Standard Practices (AZ 602.641.8254, "
               "CO 720.713.1936); confirm which numbers families should call. (3) No Washington guidance: "
               "WA students are dropped for 0% monthly activity rather than blocked. Fix before publishing."),
    dict(
        key="gifted-talented", type="faq",
        title="How do I enroll my student in the Gifted and Talented (GT) program?",
        url="enroll-student-in-gifted-and-talented-program",
        summary="How students qualify for Gifted and Talented, whether previously identified at another "
                "school or being evaluated for the first time.",
        keywords="GT program, gifted and talented, ALP, advanced learning plan, GT testing, cognitive assessment, "
                 "benchmark assessment, eligibility",
        categories=["Student_Services_Support", "Enrollment_Admissions", "Academics"],
        html="""<p>This article explains how students qualify for the Gifted and Talented (GT) program, whether they were identified as GT at another school or are being evaluated for the first time.</p>
<h3>Students previously identified as Gifted and Talented</h3>
<ol>
<li>Submit documentation showing how your student was identified as GT, such as cognitive assessment results, benchmark assessment results, social-emotional gifted inventories or other identification documents.</li>
<li>Provide a current Advanced Learning Plan (ALP) showing the area of giftedness and GT goals.</li>
<li>You will be asked for these documents during enrollment.</li>
<li>We will also request GT documentation from your child’s previous school.</li>
<li>Once the documentation is reviewed and meets portability criteria, a GT teacher will contact you to create an updated ALP and set goals.</li>
</ol>
<p><b>Note:</b> ALP meetings happen three times a year to review progress and adjust programming. In these meetings the GT teacher discusses ways to strengthen your child’s area of giftedness.</p>
<h3>Students not yet identified as gifted</h3>
<ul>
<li>Universal GT testing is offered in 2nd and 6th grades. Testing in other grades can be requested.</li>
<li>Students need a body of evidence to show eligibility, including:
<ul>
<li>Cognitive assessment scores at the 95th percentile or higher</li>
<li>Benchmark assessments showing above-grade-level performance</li>
<li>Social-emotional gifted inventory results</li>
<li>Other relevant evidence, depending on the area being evaluated</li>
</ul></li>
<li>The Gifted and Talented Coordinator reviews the testing and documentation to decide eligibility.</li>
<li>Parents and guardians are told the results, including next steps for entering the program if eligible.</li>
</ul>
<h3>Helpful tips</h3>
<ul>
<li>GT services and eligibility vary by state.</li>
<li>Keep assessment documents and prior ALPs handy when you submit requests.</li>
</ul>""" + help_block('For more information or to be connected with the Gifted and Talented Coordinator, email '
                     '<a href="mailto:help@myschool.org">help@myschool.org</a>.'),
        review=None),
    dict(
        key="iep-enrollment", type="faq",
        title="What should I know about enrollment for students with an IEP?",
        url="enrollment-for-students-with-an-iep",
        summary="How an active IEP is reviewed by the Special Services Director before enrollment, how a "
                "student is evaluated for an IEP, and IEP support after enrollment.",
        keywords="IEP, Individualized Education Program, special education, enrollment, special services, RTI, "
                 "student support, Colorado IEP",
        categories=["Student_Services_Support", "Enrollment_Admissions"],
        html="""<p>If your student has an active Individualized Education Program (IEP), our Special Services (Special Education) Director must review it before enrollment can be completed. This makes sure we can provide the services your student needs.</p>
<h3>Step 1: Submit IEP records</h3>
<ol>
<li>A records request must be submitted right away so we receive the IEP and related documents from your student’s previous school.</li>
<li>Once received, the IEP is sent to the Special Services Director for review and attached to your student’s records.</li>
<li>If the IEP can be accommodated, you will be told that enrollment can continue.</li>
<li>If we cannot provide the services in the IEP, the Special Services Director will contact you directly.</li>
</ol>
<p><b>Note:</b> Colorado families must have any current IEP reviewed and approved by our Special Services team before enrollment can be completed, because of differing state requirements.</p>
<h3>Step 2: If your child may need an IEP</h3>
<ul>
<li>There is a required evaluation process to decide eligibility.</li>
<li>It includes multiple educational evaluations; participation from the student, parents and teachers; and required Response-to-Intervention (RTI) classes.</li>
<li>Afterwards, the Special Services Director reviews the results and decides whether an IEP is needed.</li>
</ul>
<h3>Step 3: IEP support after enrollment</h3>
<ul>
<li>Students with approved IEPs are assigned a special services teacher who works with them regularly.</li>
<li>IEP meetings are held regularly with parents, the special services teacher, the Special Services Director and general education teachers to make sure goals are met and support is provided.</li>
</ul>""" + help_block('For questions about IEP review or enrollment, email our team at '
                     '<a href="mailto:help@myschool.org">help@myschool.org</a>.'),
        review=None),
    dict(
        key="504-plan", type="faq",
        title="How do I enroll my student with a 504 Education Plan?",
        url="enroll-student-with-504-education-plan",
        summary="How to tell the school about an active 504 Education Plan during enrollment, how to request "
                "a new 504 plan, and annual reviews.",
        keywords="504 plan, accommodations, student support, enrollment, 504 coordinator, annual review",
        categories=["Student_Services_Support", "Enrollment_Admissions"],
        html="""<p>If your student has an active 504 Education Plan, tell the school during enrollment so your student receives the accommodations they need.</p>
<h3>Step 1: Submit 504 documentation</h3>
<ol>
<li>If your student has an active plan, submit a records request right away so we receive the 504 documents from your student’s previous school.</li>
<li>Once received, the 504 Coordinator will contact you to schedule a meeting to review the plan and make sure the accommodations are put in place in the classroom.</li>
</ol>
<h3>Step 2: If your child may need a 504 plan</h3>
<ul>
<li>Submit a referral form along with documentation from your child’s physician.</li>
<li>The 504 Coordinator will contact you if more documentation is needed.</li>
</ul>
<h3>Step 3: Annual review</h3>
<p>Annual reviews with parents, the student, teachers and the 504 Coordinator make sure accommodations stay appropriate and are updated as needed.</p>""" + help_block('For more information or questions about 504 plans, email our team at '
                     '<a href="mailto:help@myschool.org">help@myschool.org</a>.'),
        review=None),
]
