# My Cook Book - almost everyone likes food

My Cook Book is a recipe-sharing website developed as a milestone project while studying to become a full-stack web application developer at City of Bristol College. The idea grew from a brainstorming session: rather than choose an abstract topic, I drew inspiration from food and the recipes people share.

The site lets visitors discover recipes and gives registered users a place to publish and manage their own.

![Project Submission](https://img.shields.io/badge/Submitted-Dec%2026-orange)
![GitHub contributors](https://img.shields.io/badge/Contributors-1-green)
![GitHub languages](https://img.shields.io/badge/Languages-4-blue)
![HTML validation](https://img.shields.io/badge/w3%20HTML-validated-yellow)
![CSS validation](https://img.shields.io/badge/w3%20CSS-validated-aqua)

## TABLE OF CONTENT

* [User Experience (UX)](#user-experience-ux)
    * [Key Features](#key-features)
    * [User Stories](#user-stories)
        * [Client / Site Owner](#client-goals-site-owner)
        * [First Time Visitors](#first-time-visitor-goals)
        * [Frequent / Returning Visitors](#frequent--returning-visitor-goals)

* [Design](#design)
    * [Color Scheme](#color-scheme)
    * [Typography](#typography)
    * [Imagery](#imagery)
    * [Wireframes](#wireframes)
        * [Landing Page](#landing-page)
        * [Recipe Details Page](#recipe-details-page)
        * [Profile Page](#profile-page)
        * [Profile Settings Page](#profile-settings-page)
        * [Add / Edit Recipe Page](#add--edit-recipe-page)
    * [Page Features & Goals Solved](#page-features--goals)
    * [Accessibility](#accessibility)

* [Technology Used](#technology-used)
    * [Coding Languages](#coding-languages)
    * [Frameworks, Libraries & Programs](#frameworkslibraries--programs)

* [Deployment & Local Development](#deployment--local-development)
    * [Deployment](#deployment)
    * [Local Development](#local-development)
        * [Requirements](#requirements)

* [Testing](#testing)
    * [Test Results](#test-results)

* [Credits](#credits)

* [Conclusion](#conclusion)

* [Acknowledgement](#acknowledgement)
---

## User Experience (UX)

The main goals are to make recipes easy to find and read, and to give recipe authors a straightforward way to share and manage their posts.

Typical user journeys:

1. A visitor opens the recipe list, searches for a dish or author, and reads a recipe.
2. A visitor can create an account.
3. A signed-in author creates a recipe, adds an image, and chooses whether to publish it.
4. A signed-in user visits their profile to manage recipes or update account details.

#### Key Features

- Browse and search published recipes by title, description, or author.
- View recipe details and recipe images.
- Create recipes, add images, and edit or delete recipes.
- Set recipe visibility to public or private.
- View your recipes from a personal profile.
- Create an account, sign in, and update your username, email address, or password.
- Delete your account. This also deletes recipes created by that account.
- Responsive layout built with Bootstrap and project-specific styling.

### User Stories

#### Client Goals (site owner)

* I want site visitors to be able to view all recipes
* I want site visitors to be able to create an account
* I want site visitors to be able to manage their own account
* I want site visitors to be able to add, edit & delete their recipes
* I want site users to be able to update their own information
* I want site users to be able to delete their own account

#### First Time Visitor Goals

* I want to view all the recipes publicly available on the site
* I want to search the site for dishes
* I want to create an account
* I want to be able to upload my own dishes
* I want to update the details of my uploaded dishes
* I want to manage my own accout (including Delete it, if I need to)

#### Frequent & Returning Visitor Goals

* I want to view all the recipes publicly available on the site
* I want to search the site for dishes
* I want to create an account
* I want to be able to upload my own dishes
* I want to update the details of my uploaded dishes
* I want to manage my own accout (including Delete it, if I need to)

## Design

### Color Scheme

This website uses a palette of pastel colors to provide visitors a clean visual experience. Most of the color scheme was chosen from [Coolors](https://coolors.co/).

The top nav is [White](https://coolors.co/ffffff) with a thin [Apricot](https://coolors.co/ffe5b4) bottom border to clearly show the point where the header content transitions into the main content.

The main content of the site uses [Porcelain](https://coolors.co/fefefa) which feels like a blend of the top-nav and its border.

The footer is just [Black](https://coolors.co/000000) while some buttons are also [Black](https://coolors.co/000000), I have opted for [Red](https://coolors.co/ff0000) to indicate negative actions.

![My Cook Book by Coderlawa - color scheme](media/colors/cook.png)

### Typography

[Google Fonts](https://fonts.google.com/) is the exclusive source used for all copy on this website. The only font listed below was selected for its uniqueness with the intention of potentially educating users about other regions of the world.

* [Montserrat](https://fonts.google.com/specimen/Montserrat) has been used extensively throughout this project to highlight its dynamicism while having sans-serif as a redundancy.

### Imagery

The images used to populate this project for submission where sourced randomly from [Google Search](https://www.google.com).

### Wireframes

The wireframes below only show the project on a large screen (i.e. tablets, laptops & desktops)

#### Landing Page
![Landing Page](media/wireframes/Landing%20page.webp)

#### Recipe Details Page
![Recipe Details Page](media/wireframes/Recipe%20Details%20Page.webp)

#### Profile Page
![Profile Page](media/wireframes/Profile%20Page%20-%20Recipes.webp)

#### Profile Settings Page
![Profile Settings Page](media/wireframes/Profile%20Page%20-%20Settings.webp)

#### Add / Edit Recipe Page
![Add Recipe Page](media/wireframes/Add%20Recipe%20Page.webp)

### Page Features & Goals

* BASE: Every page in this project extends a base html which supplies the Site Name, the Search Bar, the Account Access Portal and the Footer.

![Site Header](media/features/base-top.png)

![Site Footer](media/features/base-foot.png)

##### This website is made up of 6 pages:

The features in these pages handle all the [Site's Stakeholders Goals](#user-stories)

* LANDING PAGE: Shows all the publicly shared recipes uploaded to the site

![Site Dishes](media/features/recipes.webp)

* RECIPE DETAILS PAGE: This page ordinarily contains the details of each individual dish and has additional features for a dish's owner

![Recipe Details](media/features/recipe-details.webp)

* PROFILE PAGE: This page is only accessible to signed-in users

![Profile Page](media/features/profile.webp)

* PROFILE SETTINGS PAGE: On this page, site visitors who have an account are able to update the details of their profile & delete their own profile

![Profile Settings](media/features/profile-settings.webp)

* ADD / EDIT RECIPE PAGE: Both of these pages use the same layout - but perform differently based on the site visitor's objective (i.e. for Adding New Recipes or Editing Existing Recipes)

![Add Recipe](media/features/add-recipe.webp)

![Edit Recipe](media/features/edit-recipe.webp)

### Accessibility

I have adopted the best practices available for making websites usable to individuals who depend on screen-readers by making this project as accessible as possible by;

* Used semantic HTML.
* Used descriptive "alt" attributes on images.
* Ensured sufficient color contrast throughout the site.

## Technology Used

### Coding Languages

For this body of work, the following coding languages have been used;

* HTML
* CSS
* JavaScript
* Python - Python package versions are listed in [`requirements.txt`](requirements.txt).

### Frameworks,Libraries & Programs

[Bootstrap (v5.3)](https://getbootstrap.com/) - codes for the navbar, tabs, cards and general site designing. More designing was done in the style.css file.

[Birme](https://www.birme.net/) - for converting images to .webp format.

[Figma](https://www.figma.com) - used to create the wireframes

[Font Awesome](https://fontawesome.com/i) - used for all icons & their animations on the site.

Git - for version control.

Copilot - for debugging & completing difficult coding logic

[GitHub](https://github.com/) - for saving & storage of files for the website.

[Google Fonts](https://fonts.google.com/) - used for all literature on this website.

[Shields](https://shields.io/badges) - for making badges added to this README.md file.

- - -

## Deployment & Local Development

### Deployment

Heroku is the primary platform used to deploy this project as a live website. The steps followed to ensure successful deployment are as follows;

1. Log-In / Sign-Up for [Heroku](https://dashboard.heroku.com)
2. Select "Create new app" in the signed-in user's dashboard 
3. Give the new app a title & choose the relevant region
4. In the newly created app, click on the "Deploy" tab
    * In this tab, connect your GitHub account & choose the relevant repository
5. Go to the "Settings" tab, click the "Reveal Config Vars" buttons
6. Populate each "Key" with the correct variable (i.e. `SECRET_KEY`, `CLOUDINARY_URL` etc) & "Value" with the correct information - these are stored in the `env.py` file
7. Return to the "Deploy" tab, scroll to the bottom of the page & click DEPLOY.

### Local Development

### Requirements

- Python 3.12 or another Python version supported by the pinned Django release
- pip
- A Cloudinary account if you want to upload recipe images

#### Install

```bash
git clone https://github.com/coderlawa/mileThree.git
cd mileThree
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows PowerShell, activate the virtual environment with:

```powershell
.venv\Scripts\Activate.ps1
```

#### Configure environment

The project reads `SECRET_KEY` from the environment and imports a root-level `env.py` when one exists. The `env.py` file is git-ignored; keep credentials out of version control. For local development, create it with your own values:

```python
import os

os.environ["SECRET_KEY"] = "replace-with-a-local-secret"
os.environ["CLOUDINARY_URL"] = "cloudinary://<api-key>:<api-secret>@<cloud-name>"
```

Set `CLOUDINARY_URL` to the credentials for your Cloudinary account. You can instead provide these values as environment variables before starting Django.

Account signup requires email verification. Locally, verification emails are printed in the `runserver` terminal. On Heroku, the app uses SMTP; configure your email provider's settings in Heroku Config Vars as described in [Deployment notes](#deployment-notes).

#### Initialize and run

```bash
python manage.py migrate
python manage.py runserver
```

To create an administrator account for `/admin/`, run:

```bash
python manage.py createsuperuser
```

- - -

## Testing

There are 2 types of tests that can be done for web development;
1. Manual Testing / Behaviour-Driven Development
    This development framework has been employed for the creation of our website because it helps to map out a User's journey. It follows the flow of "As A ...", "I want ...", "So that ...". This testing mindset is essential for putting the developer in the shoes of the final end-user. It does not require any special software to run tests.

2. Automatic Testing / Test-Driven Development
    This testing framework flows thus; Given -> When -> Then. It is widely employed as the best mindset for planning out the flow of backend logic. These tests should be written before the software is developed as it guides the development process. It requires software to run the tests.

#### Tests and current status

Run the automated tests with:

```bash
python manage.py test
```

The latest local run discovered 26 tests, and all 26 passed. The recipe-visibility tests resolve the detail URL by its Django route name so they stay aligned with the configured URL pattern. Accessibility regression tests cover the homepage and recipe-list heading hierarchy. The Django system check passes without warnings.

### Test Results

![HTML Result](media/nuHTML.png)

![CSS Result](media/w3css.png)

![Lighthouse](media/lighthouse.png)

![Wave Webaim](media/wave.png)

## Deployment notes

The repository includes a Heroku `Procfile` using Gunicorn, and WhiteNoise serves compressed, fingerprinted static files with long-lived cache headers in production. On Heroku, Django expects a persistent PostgreSQL database in `DATABASE_URL`; local development continues to use SQLite when that variable is absent. The Heroku release phase applies committed migrations before the new web release starts.

Before deploying, attach a Heroku Postgres database so Heroku supplies `DATABASE_URL`. Set a strong `SECRET_KEY` in Heroku Config Vars, and do not set `DEBUG=true` or the local-only `DEVELOPMENT` variable there. Configure `CLOUDINARY_URL` for uploaded recipe images.

For signup verification email, configure these Heroku Config Vars using the values supplied by your SMTP email provider:

- `EMAIL_HOST` — SMTP server address
- `EMAIL_PORT` — usually `587` for TLS
- `EMAIL_USE_TLS` — `True` for port 587
- `EMAIL_USE_SSL` — `False` for port 587 (use SSL instead of TLS if your provider requires port 465)
- `EMAIL_HOST_USER` — SMTP username
- `EMAIL_HOST_PASSWORD` — SMTP password or provider API key; keep it secret
- `DEFAULT_FROM_EMAIL` — a sender address verified with your provider, such as `My Cook Book <you@example.com>`

The app selects Django's SMTP backend on Heroku and the console backend locally. Do not set `EMAIL_BACKEND` on Heroku to the console backend.

After deploying and running migrations, update the Django Site record (ID 1) so verification links use your real domain. In the Heroku terminal run `heroku run python manage.py shell --app YOUR_APP_NAME`, then:

```python
from django.contrib.sites.models import Site
site = Site.objects.get(pk=1)
site.domain = "YOUR_APP_NAME.herokuapp.com"
site.name = "My Cook Book"
site.save()
```

Replace `YOUR_APP_NAME` with the Heroku app name (without `https://`).

The release phase runs `python manage.py migrate --noinput`; make sure required migration files are committed. Collect static files during the build and review production `ALLOWED_HOSTS`, CSRF trusted origins, and the Django deployment checklist. Heroku's local filesystem is temporary, so do not use SQLite or local media storage for persistent production data.

Never commit secrets or production credentials to the repository.

## Credits

* The inspiration for this project came from watching my beautiful wife prepare meals for our home beside my workstation and I thought to myself - wouldn't it be nice if made something where it can be recorded and shared with the world.

* Some of the technical solutions were developed alongside my Digital Assistant - Copilot. What an incredible time for me (someone coming from a Law & Human Resources background) to become a Web App Dev.

## Conclusion

This is my most technical project, thus far and I cannot wait to begin building site came from [LAND3](https://www.land3.net) - the reason I ventured into Web Dev. I hope you find this website fun to navigate and interact with and if you wish to contact me, email - <b> tom.ogun@icloud.com </b>

## Acknowledgement

I want to thank Manuel Romero (my tutor) for all his patience and understanding



