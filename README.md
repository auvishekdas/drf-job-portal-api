# Django Job Portal API

Welcome to the **Django Job Portal API** project! This is a modern backend web application built using Python, Django, and Django REST Framework (DRF).

## 🛠️ Tech Stack
- **Language:** Python
- **Framework:** Django & DRF
- **Version Control:** Git & GitHub

## 📝 Today's Progress (Day 01)
- Created Django project (`Jobportal`) and app (`Job`).
- Configured virtual environment (`venv`).
- Set up `.gitignore` and organized static/template folders.
- Successfully ran the local development server and tested the base view.

## 📝 Today's Progress (Day 02)
- Updated the browser tab title to **"International Job Portal"** in the navigation template.
- Implemented styled main text headings with **"International Job Portal"** in distinct colors (purple and black) within the UI.
- Implemented Bootstrap grid system (`container`, `row`, `col-sm-4`) for a responsive layout.
- Successfully integrated static images and Font Awesome social media icons (Twitter, Facebook, Instagram, LinkedIn) into the layout.
- Tested and verified the updated frontend design locally on the development server.

## 📝 Today's Progress (Day 03)
- Navigation Bar Design & UI Customization
- Designed and structured a responsive navigation bar (`navigation.html`) using Bootstrap 4.
- Added essential menu links (Home, Jobs, User Login, Recruiter Login, Admin Login, Contact) in a single horizontal line.
- Integrated Font Awesome icons for all navigation items to enhance UI aesthetics.
- Applied custom CSS styling with `white-space: nowrap` and smooth hover effects (background color change, rounded corners, and bold text).

## 📝 Today's Progress (Day 04)
- Homepage Body Design & Placed Candidates Section
- Designed and structured the homepage (`index.html`) extending the base layout and integrating the navigation component.
- Added a full-width promotional banner image (`container-fluid`) at the top of the homepage.
- Developed an "Our Placed Candidates" section utilizing Bootstrap grid system (`container`, `row`, `col-md-3`).
- Styled candidate profile images into circular avatars using `border-radius: 50%` with absolute positioned caption overlays.
- Tested and verified the updated frontend UI design locally on the development server.

## 📝 Today's Progress (Day 05)
- **Login Pages Creation:** Created separate HTML templates for Admin, Recruiter, and User logins.
- **Navigation Integration:** Added smooth routing links for all login pages inside `navigation.html`.
- **Views & URLs Configuration:** Configured respective view functions in `views.py` and mapped clean URL routes in `urls.py`.
- **Security & Styling:** Implemented Django CSRF protection in forms and styled the UI components locally.
- **Local Testing:** Verified all login interfaces successfully on the local development server.

## 📝 Today's Progress (Day 06)
- **Footer Component Creation:** Created a dedicated `footer.html` template file to maintain a clean and modular layout structure across the Django job portal project.
- **Styling & Layout Structure:** Implemented a custom black background with 100% width and a fixed height, integrating responsive Bootstrap grid components (`container`, `row`, `col-md-4`).
- **Contact Info & Icon Integration:** Added a "Contact Information" section featuring a stylized map marker icon (`fa-map-marker`) and custom inline CSS styling (`color: chartreuse; font-size: 18px;`).
- **Template Inclusion:** Successfully rendered and integrated `footer.html` into the main `index.html` layout using Django's template inclusion tag (`{% include 'footer.html' %}`).
- **Local Testing:** Verified the updated footer UI design and responsiveness locally on the development server to ensure visual accuracy.

## 📝 Today's Progress (Day 07)
- **Comprehensive Footer Design & UI Enhancement:** Updated the `footer.html` component into a structured 3-column layout featuring Contact Information (location, email, phone, and GitHub links), International Job Placement details, and a functional Newsletter subscription form with custom styling.
- **Template Inclusion:** Successfully rendered and integrated `footer.html` into application layout templates (including `user_login.html`) using Django's template inclusion tag (`{% include 'footer.html' %}`).
- **Local Testing & Verification:** Verified the updated layout, responsiveness, and visual alignment successfully on the local development server (`localhost:8000`).

## 📝 Today's Progress (Day 08)
- **Database Migration & Setup:** Executed database migration commands (`python manage.py migrate`) to apply and update the required table schemas locally.
- **Superuser Account Creation:** Created a secure superuser account (`python manage.py createsuperuser`) with designated username and credentials for administrative access.
- **Admin Dashboard Authentication & Testing:** Successfully logged into the Django administration panel (`/admin/`) using the superuser credentials and verified the authentication and user management interface (`Groups` and `Users`) on the local development server (`localhost:8000`).

## 📝 Today's Progress (Day 09)
- **Candidate User Model Creation (`models.py`):** Developed the `CandidateUser` model linked with Django's built-in `User` model via a ForeignKey, adding essential fields including `mobile`, `image`, `gender`, and `type` with a string representation (`__str__`).
- **Admin Panel Registration (`admin.py`):** Registered the `CandidateUser` model successfully within the Django administration module to manage candidate data seamlessly.
- **Admin Dashboard Testing & Verification:** Verified the updated database models on the local development server (`localhost:8000/admin/`), ensuring the `Candidate users` section and input forms render and function correctly.

## 📝 Today's Progress (Day 10)
- **User Login UI Enhancement (`user_login.html`):** Added a "Create an account" button alongside the login form, linking it dynamically to the signup route using Django template tags (`{% url 'user_signup' %}`).
- **User Signup Page Integration & Routing (`views.py` & `urls.py`):** Configured the `user_signup` view function and established the respective URL routing path to seamlessly transition from the login page to the signup interface.
- **Interactive Signup Form Design (`user_signup.html`):** Developed a responsive signup template with navigation, custom marquee styling, and bootstrap grid input fields for "First Name" and "Last Name", successfully enabling users to navigate from login and access the complete signup view on the local server (`localhost:8000/user_signup`).

## 📝 Today's Progress (Day 11)
- **Comprehensive Signup Form Expansion (`user_signup.html`):** Enhanced the registration template by adding dedicated input fields for Contact Number, Email Address, Password, and Confirm Password within a structured bootstrap grid layout.
- **Interactive Gender & File Upload Fields (`user_signup.html`):** Implemented custom inline radio buttons for gender selection (Male/Female) with styled borders and integrated a file upload field for profile images (`enctype="multipart/form-data"`).
- **UI Layout & Form Alignment Fixed:** Refined the HTML structural tags, resolving overlapping issues and ensuring a clean, responsive, and professional user interface presentation on the local development server (`localhost:8000/user_signup`).

## 📝 Today's Progress (Day 12)
- **Mandatory Field Validation (`required`):** Implemented the `required` attribute across all essential signup form input fields to ensure users cannot submit empty values.
- **Client-Side Password Matching (JavaScript):** Integrated a custom JavaScript validation function (`checkpass()`) to verify that the Password and Confirm Password fields match prior to form submission, triggering an alert and focusing on the confirm field upon a mismatch.
- **Contact Number Input Optimization (`type="tel"`):** Configured the contact number field with `type="tel"` to trigger optimal numeric keypads on mobile devices and refined form interactivity.
- **Local Server Testing & Verification:** Successfully tested and verified the signup form layout, inline JavaScript validation alerts, and input functionalities on the local development server (`localhost:8000/user_signup`).

## 📝 Today's Progress (Day 13)
- **OS Module Import (`settings.py`):** Imported the built-in Python `os` module at the top of the settings file to manage directory paths dynamically.
- **Media Settings Configuration (`settings.py`):** Configured `MEDIA_URL = '/media/'` and `MEDIA_ROOT = os.path.join(BASE_DIR, 'media')` to properly store and handle uploaded user files and profile images.
- **Media URL Routing (`urls.py`):** Imported `settings` and `static` utility functions, and extended `urlpatterns` with `+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` to serve media files during development.
- **Local Server Testing & Verification:** Successfully tested and verified the backend settings and media handling configuration on the local development server.

## 📝 Today's Progress (Day 14)
- **User Signup Workflow Completion:** Successfully implemented and debugged the complete user registration workflow from frontend to backend.
- **Form Data & File Handling (`views.py`):** Handled `POST` requests and profile image uploads securely using `request.POST.get()` and `request.FILES`, resolving `MultiValueDictKeyError` issues.
- **Database Object Creation:** Integrated Django's built-in `User.objects.create_user()` with custom candidate creation logic to store user credentials and files safely.
- **Template Modernization (`user_signup.html`):** Updated legacy `ifequal` tags to modern Django `if` conditional tags and added `enctype="multipart/form-data"` to the form.
- **JavaScript Alerts & Redirection:** Configured popup success notifications (`alert("Signup Successful")`) and automated redirection to the login page (`user_login`).
- **End-to-End Testing & Verification:** Successfully tested, debugged, and verified the entire user signup process on the local development server (`localhost:8000/user_signup`).

## 📝 Today's Progress (Day 15)
- **User Login Authentication (`views.py`):** Successfully implemented the `user_login_request` view using Django's built-in `authenticate()` and `login()` functions to verify user credentials securely.
- **Candidate User Verification & Exception Handling:** Integrated `try-except` blocks and `Candidateuser` model queries to ensure that only registered candidates can log in, handling invalid inputs gracefully.
- **Secure Dashboard Access (`user_home`):** Created the `user_home` view and protected it with `request.user.is_authenticated` to prevent unauthorized direct URL access.
- **Dynamic JavaScript Alerts & Redirection (`user_login.html`):** Configured conditional template tags (`{% if error %}`) to trigger browser alert notifications (`Login Successful` or `Invalid Login Credentials`) and automated redirection using `window.location`.
- **URL Routing & Template Setup:** Added the `user_home` path in `urls.py` and structured the `user_home.html` template extending navigation bars and static blocks.
- **Local Server Testing & Verification:** Successfully tested and verified the complete login flow and secure redirection on the local development server (`localhost:8000/user_login`).

## 📝 Today's Progress (Day 16)
- **User Navigation Bar (`user_navigation.html`):** Created a dedicated, customized navigation bar for authenticated users featuring `Home`, `Job List`, `Change Password`, and `Logout` options with appropriate icons.
- **Template Integration (`user_home.html`):** Successfully integrated and included the `user_navigation.html` component into the user dashboard layout for seamless navigation.
- **User Logout Functionality (`views.py`):** Implemented the `logout_request` view leveraging Django's built-in `logout()` function to securely terminate user sessions.
- **URL Routing Configuration (`urls.py`):** Configured the dedicated URL path for the logout feature (`path('logout/', logout_request, name='logout')`).
- **Session Flow & Dashboard Verification:** Verified the complete authentication cycle where successful login directs users to the protected `user_home` dashboard displaying all features (Home, Job List, Change Password, and Logout), and clicking logout safely terminates the session, redirecting back to the local server's public home page output (`localhost:8000`).

## 📝 Today's Progress (Day 17)
- **Recruiter Signup Template (`recruiter_signup.html`):** Created the recruiter registration page by adapting the user signup layout with `{% load static %}`, `{% block body %}`, `{% include 'navigation.html' %}`, and `{% include 'footer.html' %}`, along with a marquee header (`Recruiter Signup`), CSRF token, form fields (`First Name`, `Last Name`, `Contact Number`, `Company`, `Email Address`, `Password`, `Confirm Password`, `Gender`, `Image`), and submit button.
- **Client-Side Validation & Alert Handling (`recruiter_signup.html`):** Added JavaScript password matching validation (`document.signup.password` check returning `false` on mismatch or `true` on match) and conditional template alerts (`error == "no"` showing `Signup Successful` with redirect to user login, and `error == "yes"` showing `Something went wrong, please try again`).
- **Recruiter Login Link Integration (`recruiter_login.html`):** Updated the recruiter login page with `{% url 'recruiter_signup' %}` so recruiters can navigate directly to the signup page from the login screen.
- **Recruiter Model Definition (`models.py`):** Defined the `Recruiter` model inheriting from `models.Model` with fields for `user`, `mobile`, `image`, `gender`, `company`, `type`, and `status`.
- **Recruiter Signup View (`views.py`):** Implemented the `recruiter_signup` view handling `POST` requests to extract form data (`f_name`, `l_name`, `password`, `email`, `contact`, `gender`, `company`) and uploaded files (`request.FILES.get('image')`), creating the Django `User` and `Recruiter` records inside a `try-except` block and rendering `recruiter_signup.html`.
- **URL Routing & Local Verification (`urls.py`):** Configured `path('recruiter_signup/', views.recruiter_signup, name='recruiter_signup')` and verified the rendered `localhost:8000/recruiter_login` and `localhost:8000/recruiter_signup` pages on the local development server.

## 📝 Today's Progress (Day 18)
- **Recruiter Home Template (`recruiter_home.html`):** Created the recruiter dashboard template using `{% load static %}`, `{% block body %}`, `{% include 'user_navigation.html' %}`, and `{% endblock %}` to structure the authenticated recruiter view.
- **Pending Status Alert (`recruiter_login.html`):** Added conditional template alert handling (`error == "not"` / pending status) rendering `<script>alert("Your Login Status is Pending");</script>` inside the template block.
- **Admin Model Registration (`admin.py`):** Registered the recruiter user model in Django admin using `admin.site.register(recruiter_user)` so recruiter accounts and approval status can be managed from the admin panel.
- **Recruiter Home & Login Views (`views.py`):** Implemented `recruiter_home` with `request.user.is_authenticated` check (redirecting unauthenticated users to `recruiter-login` and rendering the recruiter home template), and updated `recruiter_login` to authenticate credentials, verify `user1.type == 'recruiter'` and `user1.status != 'pending'`, log in approved users, or set status/error messages (`Not accepted` / `Invalid user`).
- **End-to-End Flow Verification:** Tested recruiter signup (`localhost:8000/recruiter_signup`) showing `"Signup Successful"`, followed by recruiter login (`localhost:8000/recruiter_login`) displaying `"Your Login Status is Pending"` for unapproved accounts.

## 📝 Today's Progress (Day 19)
- **Admin Home & Navigation Templates (`admin_home.html`, `admin_navigation.html`, `view_users.html`):** Built the admin navigation bar (`Home`, `New_Recruiter_Request`, `View Recruiters`, `View Users`, `Change Password`, `Logout`) and integrated it into `admin_home.html` and `view_users.html` using `{% load static %}` and `{% include %}`.
- **Admin Login Feedback & Redirect (`admin_login.html`):** Added conditional template handling to display `"Login Successful"` and redirect to `admin_home` on valid login (`error == "no"`), or show `"Invalid Login Credentials, Please Try Again"` on failure (`error == "yes"`).
- **Admin Authentication & Routing (`views.py`, `urls.py`):** Configured the `admin_home` URL route and implemented `admin_login` with `authenticate()`, `user.is_staff` check, and `login()` session handling.
- **End-to-End Verification:** Verified admin login at `localhost:8000/admin_login` (`"Login Successful"`) and redirection to `localhost:8000/admin_home`.

## 📝 Today's Progress (Day 20)
- **Admin Navigation Link (`admin_navigation.html`):** Linked the `View Users` menu item to `{% url 'view_users' %}` for direct navigation from the admin panel.
- **View Users Routing & Authentication (`urls.py`, `views.py`):** Configured the `view_users` route and implemented `view_users` with `request.user.is_authenticated` check and `CandidateUser.objects.all()` data query.
- **Candidate Users Table (`view_users.html`):** Rendered candidate records in a table layout (`S.No.`, `Full Name`, `Email ID`, `Contact`, `Gender`, `Image`, `Action`) using `{% for i in data %}`.
- **Signup & Model Field Alignment (`user_signup.html`, `views.py`, `models.py`):** Standardized `mobile` field naming across signup input, view creation (`CandidateUser.objects.create`), and model definition so candidate contact numbers render accurately.
- **End-to-End Verification:** Logged in via `admin_login`, navigated to `view_users`, and verified candidate user rows including contact numbers display properly.

## 📝 Today's Progress (Day 21)
- **DataTables Export Integration (`view_users.html`):** Integrated DataTables buttons (Copy, Excel, CSV, PDF) and layout structure into the candidate users view.
- **CDN & Script Sequencing (`view_users.html`):** Properly ordered DataTables CSS, JS, export extension libraries (`jszip`, `pdfmake`), and initialization script (`new DataTable('#example', ...)`) after the table element.
- **Table Interactivity & UI:** Enabled live search, pagination, and file export functionalities on the `id="example"` candidate table.
- **End-to-End Verification:** Verified that the export buttons, search bar, and data rows render and function correctly on the `view_users` page.

## 📝 Today's Progress (Day 22)
- **Delete Action Link (`view_users.html`):** Added a delete link (`{% url 'delete_user' i.id %}`) in the `Action` column for each candidate user row.
- **Delete Route & View (`urls.py`, `views.py`):** Configured `path('delete_user/<int:pid>/', delete_user, name="delete_user")` and implemented `delete_user(request, pid)` with authentication check (`request.user.is_authenticated`), `CandidateUser.objects.get(id=pid)`, `.delete()`, and redirect to `view_users`.
- **Table Row Styling (`view_users.html`):** Updated table row styling (`background-color: cornflowerblue; color: ghostwhite`) so user records appear clearly.
- **End-to-End Verification:** Tested deleting a candidate user from `view_users` and confirmed the record is removed and the table updates cleanly.

## 📝 Today's Progress (Day 23)
- **Delete Confirmation (`view_users.html`):** Added a confirmation prompt (`Are You Agree?`) before executing user deletion to prevent accidental removals.
- **Recruiters Dropdown & Pending Route (`admin_navigation.html`, `urls.py`, `views.py`):** Added a `Recruiters` dropdown menu (`Pending`, `Accepted`, `Rejected`, `All Recruiter`), configured the `recruiter_pending` route and view filtering `RecruiterUser` records with `status='pending'`, and fixed template tag syntax and browser cache issues that caused a 404 error.
- **Pending Recruiters Table (`recruiter_pending.html`):** Built the pending recruiters table layout with fields including serial number, full name, email ID, contact, gender, company, image, and action.
- **Field & Variable Mapping Fix (`views.py`):** Resolved a duplicate variable name (`c`) in `recruiter_signup` where `company` was overwriting `mobile`, ensuring contact numbers and company names store separately.
- **Recruiter Delete Workflow (`views.py`, `urls.py`, `recruiter_pending.html`):** Added `delete_recruiter(request, pid)` and `delete_recruiter/<int:pid>/` using `RecruiterUser` so recruiter deletions no longer trigger `CandidateUser` `DoesNotExist` errors.

## 📝 Today's Progress (Day 24)
- **Status Column & Display (`recruiter_pending.html`):** Added the `Status` column header (`<th>Status</th>`) and bound `{{i.status}}` inside the table row so pending recruiter status displays clearly.
- **End-to-End Verification:** Ran the application and confirmed that recruiter records in the pending recruiters table properly display the `pending` status.

## 📝 Today's Progress (Day 25)
- **Change Status Template (`change_status.html`):** Created the status update template with `admin_navigation.html`, recruiter details, status selection (`Accept` / `Reject`), and status-change feedback alerts.
- **Pending Table Action Link (`recruiter_pending.html`):** Added the `Change Status` action link pointing to `{% url 'change_status' i.id %}` for each pending recruiter row.
- **URL Route & View (`urls.py` & `views.py`):** Configured `change_status/<int:pid>` in `urls.py` and implemented `change_status(request, pid)` in `views.py` to update and save `RecruiterUser.status` on `POST` requests.
- **End-to-End Verification:** Tested navigating to `/change_status/<id>`, selecting a status, and confirmed the `"Status Changes"` alert triggers properly.

## 📝 Today's Progress (Day 26)
- **Navigation Dropdown (`admin_navigation.html`):** Added links for pending, accepted, rejected, and all recruiters inside the admin navigation dropdown menu .
- **Status Views (`views.py`):** Implemented views for accepted, rejected, and all recruiters with authentication checks and status filtering (`Accept` / `Reject`) .
- **URL Routing & Status Templates (`urls.py` & Templates):** Configured URL routes for accepted, rejected, and all recruiters, and set up the corresponding templates along with redirect handling after status updates .
- **End-to-End Verification:** Tested navigating through the recruiter status pages and confirmed status updates and redirect flow work in the browser .

## 📝 Today's Progress (Day 27)
- **Recruiter Table Actions (`recruiter_all.html`):** Consolidated table action buttons into a single column by placing the `Delete` action link (`i.user.id`) cleanly below `Change Status`.
- **Candidate Delete Link (`view_users.html`):** Updated the candidate user delete action to pass `i.user.id` for deleting the corresponding user account.
- **Delete Views & URL Routing (`views.py` & `urls.py`):** Added `delete_recruiter(request, pid)` with authentication check and redirect to `recruiter_all`, and configured the `delete_recruiter/<int:pid>` URL route.
- **End-to-End Verification:** Tested deleting entries from both `/recruiter_all` and `/view_users` in the browser and confirmed the tables update properly after deletion.

## 📝 Today's Progress (Day 28)
* **Admin Navigation (`admin_navigation.html`):** Added the `Change Password` navigation link inside a `nav-item` (`<li>`) pointing to `{% url 'change_passwordadmin' %}`.
* **Change Password Template & Client Validation (`change_passwordadmin.html`):** Included `admin_navigation.html`, created the password change form (`currentpassword`, `newpassword`, `confirmpassword`), implemented `checkpass()` JavaScript validation, and handled status/error alerts (`no`, `yes`, `not`) along with logout redirect on success.
* **View & URL Routing (`views.py` & `urls.py`):** Implemented `change_passwordadmin(request)` with authentication check, current password verification (`check_password`), new password update (`set_password` and `save`), and mapped the `/change_passwordadmin` URL route.
* **Bug Fix & End-to-End Verification:** Resolved an issue where mismatched passwords still allowed changes due to a field name mismatch (`confirmpassword` in JavaScript vs `confirmnewpassword` on the input element), then verified wrong current password, mismatched new/confirm password, and successful password update flows in the browser.

## 📝 Today's Progress (Day 29)
- **User Password Change (`change_passworduser.html` & `user_navigation.html`):** Created the candidate/user password change template including `user_navigation.html` with current/new/confirm password fields, validation feedback, and added the `Change Password` navigation link.
- **Views & URL Routing (`views.py` & `urls.py`):** Implemented `change_passworduser` with authentication and password verification logic, registered its URL route, and added the missing `recruiter_home` route in `urls.py`.
- **Recruiter Status Filtering & Case-Sensitivity Fix (`views.py`):** Resolved status mismatches across pending, accepted, and rejected recruiter views and used case-insensitive matching (`status__iexact='pending'`) so pending recruiters display properly without case conflicts.
- **End-to-End Verification:** Tested user password updates and verified recruiter status filtering across pending, accepted, rejected, and all-recruiter views in the browser.

## 📝 Today's Progress (Day 30)
- **Recruiter Templates & Navigation (`add_job.html`, `change_passwordrecruiter.html`, `recruiter_home.html`):** Created `add_job.html`, `change_passwordrecruiter.html`, and `recruiter_home.html` with `recruiter_navigation.html` included, and added current/new/confirm password fields along with `error` (`"no"`, `"yes"`, `"not"`) handling.
- **Navbar User Name Display (`recruiter_navigation.html` & `user_navigation.html`):** Added `request.user.first_name` and `request.user.last_name` to both recruiter and user navigation bars so the logged-in user's full name displays cleanly on the right side.
- **Views & URL Routing (`views.py` & `urls.py`):** Implemented `change_passwordrecruiter` (with authentication and `check_password` verification) and `add_job` in `views.py`, registered their routes in `urls.py`, and fixed the missing `change_passworduser` URL route error.
- **End-to-End Verification:** Verified current password, new/confirm password mismatch alerts, navbar name rendering for both user and recruiter, and password change flows in the browser.

## 📝 Today's Progress (Day 31)
- **Add Job Page & Form (`add_job.html`):** Added the "Add Job Details" heading inside `<marquee>`, created form fields for Job Title, Start Date, End Date, Salary/Per Month, Company Logo, Experience (in Years), Skills, Description, and the Submit button with `recruiter_navigation.html` and `footer.html` included, and removed leftover signup/error redirect blocks.
- **Database Model & Migrations (`models.py`):** Created the `Job` model with `recruiter` (`ForeignKey` to `RecruiterUser`), `start_date`, `end_date`, `title`, `salary`, `image`, `description`, `experience`, `location`, `skills`, and `creationdate` fields along with `__str__` returning `self.title`, and ran `python manage.py makemigrations` followed by `python manage.py migrate`.
- **Output & Browser Verification:** Verified the `/add_job` page, form layout, fields, and footer rendering in the browser.

## 📝 Today's Progress (Day 32)
- **Job Submission & File Upload (`views.py`, `add_job.html`):** Implemented the `add_job` view to handle `POST` form submissions, retrieve form fields safely using `.get()`, upload the company logo via `request.FILES.get('logo')`, link the logged-in `RecruiterUser`, and create `Job` records with `date.today()`.
- **Model Field Alignment & Migrations (`models.py`):** Updated the `Job` model date fields to `start_date` and `end_date`, generated migrations with `python manage.py makemigrations`, and applied schema changes with `python manage.py migrate`.
- **Debugging & Error Handling (`views.py`, Terminal):** Fixed an `IndentationError` in the `try...except` block, logged `Exception` details to the terminal to identify `OperationalError: table Job_job has no column named start_date`, and verified that job records save successfully from the browser.

## 📝 Today's Progress (Day 33)
- **Job List Page & DataTables (`job_list.html`, `recruiter_navigation.html`):** Built the `job_list` page with `recruiter_navigation.html`, added the `Manage Job Details` marquee banner, linked `{% url 'job_list' %}` in the navigation bar, and integrated DataTables with export buttons (`Copy`, `Excel`, `CSV`, `PDF`) and search/pagination controls.
- **View & Queryset Setup (`views.py`):** Connected `User` and `RecruiterUser` in the view to fetch job listings associated with the logged-in recruiter and pass `job` context to the template.
- **Table Alignment & Action Fix (`job_list.html`):** Fixed a misclosed `</td>` tag that placed the `Delete` button outside the `Action` cell, kept `Edit` and `Delete` buttons together inside the same `<td>`, removed the duplicate `buttons.dataTables.min.js` script tag, and verified clean column alignment in the browser.

## 📝 Today's Progress (Day 34)
- **Edit Link & Routing (`job_list.html`, `urls.py`):** Linked the `Edit` action button in `job_list.html` to `{% url 'edit_jobdetails' i.id %}` and configured `<int:pid>` routing for `edit_jobdetails` in `urls.py`.
- **Edit Job Form (`edit_jobdetails.html`):** Created the `edit_jobdetails.html` template with `recruiter_navigation.html`, the `Edit Job Details` marquee banner, pre-filled job fields, current start/end date hints, company logo preview/change option, and redirect/error alerts.
- **Edit View & Bug Fixes (`views.py`, `edit_jobdetails.html`):** Implemented the `edit_jobdetails` view with authentication check and `POST` handling, switched from `Job.objects.create()` to updating the fetched `job` instance with `.save()` (conditionally updating dates and logo), and guarded `job.image.url` with `{% if job.image %}` to prevent missing-file errors.

## 📝 Today's Progress (Day 35)
- **Circular Company Logo Styling & Verification (`edit_jobdetails.html`):** Added a `.company-logo-circle` style (`width: 100px`, `height: 100px`, `border-radius: 50%`, `object-fit: cover`, subtle border, and block display) to display the company logo as a circle without distortion while preserving the conditional image check and form behavior. After running the page in the browser, verified that the logo renders as the intended circle.
- **Template & Styling Debugging:** Resolved a template block issue (`body` block duplication/structure error) and moved dimension/styling control into the top `<style>` block instead of relying on inline width/height attributes on the image tag so the circular layout works cleanly.

## 📝 Today's Progress (Day 36)
- **Recruiter Profile Section (`recruiter_home.html`):** Added a marquee header for the recruiter profile, styled the background, and structured form fields for first name, last name, contact number, company, email address, gender, and company/recruiter image (`image.url`), along with success/error alert handling (`signup successful` / `something went wrong, please try again`).
- **Recruiter View & Browser Verification (`views.py`):** Fetched the current `request.user` and queried the corresponding recruiter record (`user=user`) in the recruiter home view, then verified in the browser that the form layout and recruiter image render properly as an initial setup ahead of further updates.

## 📝 Today's Progress (Day 37)
- **Recruiter Home View (`views.py`):** Implemented authentication check for `recruiter_home`, fetched the logged-in `request.user` and matching recruiter record (`.filter(user=user).first()`), and passed `recruiter` and `user` to `recruiter_home.html`.
- **Pre-filled Fields & Edit Options (`recruiter_home.html`):** Bound form field `value` attributes to existing data (`user.first_name`, `user.last_name`, `recruiter.mobile`, `recruiter.company`, and `user.email` with fallback to `user.username`), kept the email field `readonly` while keeping editable inputs, gender radio buttons, and file upload available for updating details.
- **Gender, Circular Image & Layout Fixes (`recruiter_home.html`):** Fixed gender radio selection (`Male` / `Female` checked state), styled the profile image as a circular avatar (`border-radius: 50%; object-fit: cover;`), and fixed the broken `<div>` tag.
- **Browser Verification:** Verified `/recruiter_home` in the browser and confirmed that first name, last name, contact number, company, email, selected gender, circular profile image, and edit options all render properly.

## 📝 Today's Progress (Day 38)
* **Profile Update Logic (`views.py`):** Handled `POST` submissions in `recruiter_home` to read updated fields (`fname`, `lname`, `mobile`, `gender`) and uploaded profile image (`request.FILES.get('img')`), saving changes to the linked `User` and `RecruiterUser` records with `error` status tracking (`"no"` / `"yes"`) wrapped in `try...except` blocks.
* **User Feedback & Redirect (`recruiter_home.html`):** Added conditional script alerts for `error == "no"` (`"Successfully Profile Updated"`) with `window.location` redirect back to `recruiter_home`, and `error == "yes"` (`"Something went wrong, Please Try Again"`).
* **Browser Verification:** Tested profile edits and image upload flow in the browser and confirmed updated data persists along with the success alert and redirect.

## 📝 Today's Progress (Day 39)
* **Candidate Profile View & Bug Fixes (`views.py`):** Implemented and refined `user_home` to update candidate profile fields (`fname`, `lname`, `mobile`, `gender`) and uploaded profile images (`img`) across `User` and `CandidateUser` models, fixed `UnboundLocalError` on `GET` requests by properly aligning context dictionary `d` and `return render` outside the `POST` block, and guarded image updates with `if i:` to prevent accidental overwrites.
* **Template & UI Refinements (`user_home.html`):** Updated candidate profile form and display bindings from `recruiter` to `candidate` (including email fallback to `candidate.user.username`), fixed radio button checked state (`candidate.gender|lower`), and styled the profile picture with circular framing (`border-radius: 50%`, `object-fit: cover`).
* **Browser Verification:** Tested `user_home` in the browser, verified profile updates and circular profile image display after submission, and confirmed the success alert and redirect flow.

## 📝 Today's Progress (Day 40)
* **Latest Jobs View & Routing (`views.py`, `urls.py`):** Implemented `latest_jobs(request)` using `Job.objects.all().order_by('-start_date')` to fetch job listings ordered by latest start date, passed context `{'job': job}` to `latest_jobs.html`, and registered `path('latest_jobs', latest_jobs, name='latest_jobs')` in `urls.py`.
* **Template, Navigation & DataTable (`latest_jobs.html`, `navigation.html`):** Created `latest_jobs.html` including `navigation.html`, kept the existing DataTable styling and export buttons (`Copy`, `Excel`, `CSV`, `PDF`), added columns (`S.No.`, `Company Name`, `Job Title`, `Location`, `Start Date`, `End Date`, `Action`) bound to `i.recruiter.company`, `i.title`, `i.location`, `i.start_date`, and `i.end_date`, and linked `Latest Jobs` in `navigation.html`.
* **Browser Verification:** Tested `/latest_jobs` in the browser and confirmed the navigation link, `Latest Jobs` heading, sorted records, DataTable controls, and export buttons render properly.

## 📝 Today's Progress (Day 41)
* **User Latest Jobs Template & Styling (`user_latest_jobs.html`):** Created `user_latest_jobs.html` matching the latest jobs layout, marquee, DataTable styling, and export controls (`Copy`, `Excel`, `CSV`, `PDF`).
* **Navigation Integration (`user_navigation.html`):** Linked `user_latest_jobs` inside `user_navigation.html` so logged-in users can open the jobs feed directly from the navigation bar.
* **Application Model (`models.py`):** Defined the `Apply` model with `ForeignKey` relations to `Job` and `CandidateUser` (`on_delete=models.CASCADE`), `resume` (`FileField(null=True)`), `apply_date` (`DateField()`), and `__str__` returning `self.id`.
* **View & Routing (`views.py`, `urls.py`):** Added `user_latest_jobs(request)` using `Job.objects.all().order_by('-start_date')`, passed `{'job': job}` to `user_latest_jobs.html`, and registered `path('user_latest_jobs', user_latest_jobs, name="user_latest_jobs")` in `urls.py`.
* **End-to-End Browser Check:** Verified the logged-in user flow—signing in, opening Jobs, viewing sorted job rows, and accessing the `Apply` option.

## 📝 Today's Progress (Day 42)
* **Placeholder Template (`job_details.html`):** Created `job_details.html` as a blank placeholder to build out the full job details and application flow next.
* **Dynamic Apply Link & Guard (`user_latest_jobs.html`):** Updated the action column to render `Applied` when `i.id` is in `li`, otherwise linking to `{% url 'job_details' i.id %}`.
* **Applied IDs & Detail View (`views.py`):** Collected applied `job.id` values into `li` inside `user_latest_jobs` for the logged-in `CandidateUser`, and added `job_details(request, pid)` fetching `Job.objects.get(id=pid)`.
* **Parameterized Routing (`urls.py`):** Registered `path('job_details/<int:pid>', job_details, name="job_details")`.
* **Flow Check:** Verified `Login to apply` for guests, `Apply` after user login, and navigation to `/job_details/1` in the browser.

## 📝 Today's Progress (Day 43)
* **Template Structure (`job_details.html`):** Added `{% load static %}`, `{% block body %}`, `{% include 'navigation.html' %}`, DataTables CSS links, and a `Job Details` marquee banner.
* **Styling & Alignment:** Added `#example` table rules (`text-align: left`, `vertical-align: middle`, `white-space: nowrap`, `first-child`, and `last-child`).
* **Placeholder Container:** Added `<div class="container">` to hold the remaining content tomorrow.
* **Browser Check:** Verified `Job Site` header (`Home`, `Latest Jobs`, `User Login`, `Recruiter Login`, `Admin Login`, `Contact`), `Job Details` banner strip, `International Job Portal` heading, and social icons.

## 📝 Today's Progress (Day 44)
* **Grid Layout (`job_details.html`):** Built the `container` > `row` layout with `col-md-4` for the job image and `col-md-6` for the core job details.
* **Dynamic Job Details:** Rendered `{{ job.image.url }}` (300px × 200px), `{{ job.title }}`, `{{ job.recruiter.company }}`, and the `View All Jobs` link back to `user_latest_jobs` using the details provided when the recruiter posted the job.
* **Location Icon:** Added `fa fa-map-marker` next to `{{ job.location }}`.
* **Browser & Flow Check:** Opened the portal and navigated to `Latest Jobs`, saw the job list with `Login to apply`, logged in as a user, clicked `Apply`, and verified that the selected job's circular/details and its job URL opened cleanly in the browser.

## 📝 Today's Progress (Day 45)
* **Job Details UI (`job_details.html`):** Added the calendar icon with `{{ job.creationdate }}`, salary display with `€` (`{{ job.salary }}`), and the `btn-danger` **Apply for this Job** submit button.
* **Browser Verification:** Confirmed the updated job details section, metadata, and action button rendered cleanly in the browser.

## 📝 Today's Progress (Day 46)
* **Job Details Sections (`job_details.html`):** Added the `div.mt-3` block with `Overview` (`{{ job.description }}`), `Experience` (`{{ job.experience }} Yrs`), `Skills` (`{{ job.skills }}`), `Start Date for Applying` (`{{ job.start_date }}`), and `End Date for Applying` (`{{ job.end_date }}`).
* **Apply Action Button Sizing:** Styled the `btn-danger` **Apply for this Job** submit button with `200px × 40px` dimensions.
* **Navigation Include Fix:** Switched the top navigation bar to `{% include 'user_navigation.html' %}` so the authenticated user menu renders properly.
* **Browser Verification:** Confirmed the updated navbar, job metadata, detailed sections, and action button rendered cleanly in the browser.

## 📝 Today's Progress (Day 47)
* **Job Details Card & Apply Link (`job_details.html`):** Wrapped the job summary in `div.container.shadow-lg.py-2.mb-2` with `col-md-4` and `col-md-6` columns, and linked the action button to `{% url 'applyjob' job.id %}`.
* **Apply View & URL Routing (`views.py`, `urls.py`):** Added the `applyjob(request, pid)` view fetching `Job.objects.get(id=pid)` and registered `path('applyjob/<int:pid>', applyjob, name="applyjob")`.
* **Template & Flow Verification:** Created `applyjob.html` (content scheduled for tomorrow) and verified in the browser that the expected `applyjob` URL and job ID resolve properly.

## 📝 Today's Progress (Day 48)
* **Template Setup & Navigation (`applyjob.html`):** Added `{% load static %}`, `{% block body %}`, `{% include 'user_navigation.html' %}`, DataTables CSS CDN links, and table alignment styles (`#example th`, `#example td`).
* **Header & Card Layout:** Added the `Apply for Job` marquee banner and wrapped the form inside `div.container.shadow-lg.py-2.mb-2`.
* **Resume Upload Form:** Built `<form method="post" enctype="multipart/form-data">` with a `form-row` layout, `Upload Your Resume` label, and `<input type="file" class="form-control" name="resume">` (CSRF token, submit button, and backend save logic planned next).
* **Browser Verification:** Confirmed the navigation bar, heading, and file picker render properly on the apply page.

## 📝 Today's Progress (Day 49)
* **Submit Button Update (`applyjob.html`):** Added `<input type="submit" value="Submit" class="btn btn-danger mt-3">` inside the resume upload form (noted `btn-dange` typo and `{% csrf_token %}` for cleanup).
* **Apply Job View Logic (`views.py`):** Implemented `applyjob(request, pid)` with authentication check (`user_login` redirect), `CandidateUser` and `Job` lookup, `date.today()` window checks (`close` / `notopen`), and `POST` resume handling via `Apply.objects.create(...)` with `error` context (`done`).
* **Browser Verification:** Confirmed the `Submit` button renders beside `Choose File` on `/applyjob/<pid>/` with no immediate errors.
* **Next Steps:** Add `{% csrf_token %}`, fix the `btn-danger` class name, verify `Apply` model fields (`resume`, `apply_date`) and indentation, and test a full end-to-end `POST` submission .

## 📝 Today's Progress (Day 50)
* **Conditional Alerts & Redirects (`applyjob.html`):** Added `{% csrf_token %}` inside the multipart resume upload form, fixed the `btn-danger` class typo, and added `{% if error == "close" %}`, `{% if error == "notopen" %}`, and `{% if error == "done" %}` blocks with `<script>` alert and redirect logic back to `user_latest_jobs` for closed applications, unopen application systems, and successful submissions.
* **Model & Migration Fix (`models.py` & `migrations/`):** Removed the underscore from `Apply.applydate` to match `views.py`, ran `makemigrations` and `migrate`, and resolved both the `TypeError` on `Apply()` keyword arguments and the `OperationalError` (`table job_apply has no column named applydate`).
* **End-to-End Verification:** Verified resume upload via `POST /applyjob/<pid>/` successfully, confirming the submission alert and the `Applied` state appearing on job listings.

## 📝 Today's Progress (Day 51)
* **Template Setup (`applied_candidate_list.html`):** Created the initial template with `{% load static %}`, `{% block body %}`, `{% include 'recruiter_navigation.html' %}`, a marquee heading for Applied Candidate List, and base alignment CSS for `#example` table columns.
* **View Logic (`views.py`):** Added `applied_candidate_list(request)` with an authentication check redirecting unauthenticated users to `recruiter_login`, fetched `Apply.objects.all()`, and rendered `applied_candidate_list.html` with the `data` context.
* **URL Routing (`urls.py`):** Added the `applied_candidate_list` path with `name="applied_candidate_list"` to wire up the new view.












