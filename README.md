# 🌐 ConnectHub – Social Media Platform

\<p align="center">   \<strong>A Platform to Connect, Share, and Interact\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Django-4.2+-green?logo=django](https://img.shields.io/badge/Django-4.2+-green?logo=django)" />   \<img src="[https://img.shields.io/badge/Database-SQLite-blue](https://img.shields.io/badge/Database-SQLite-blue)" />   \<img src="[https://img.shields.io/badge/Deployment-Vercel-black?logo=vercel](https://img.shields.io/badge/Deployment-Vercel-black?logo=vercel)" />   \<img src="[https://img.shields.io/badge/License-MIT-yellow](https://img.shields.io/badge/License-MIT-yellow)" /> \</p>

## 📌 About the Project

**ConnectHub** is a full-stack social media web application developed using Python and Django. It provides a platform where users can create accounts, connect with other users, share posts, upload images, like posts, comment on posts, and manage their personal profiles.

The application focuses on providing a simple and user-friendly social networking experience with essential social media functionalities.

## 🎯 Project Objectives

- Develop a user-friendly social networking platform.
- Enable users to communicate and interact through posts.
- Provide profile management and user connectivity.
- Implement secure user authentication.
- Allow users to share images and personal updates.
- Create an organized platform for online social interaction.

## ✨ Features

### 🔐 User Authentication

- User Registration
- User Login and Logout
- Authentication-protected pages
- Password validation

### 👤 Profile Management

- View user profiles
- Update username and email
- Add and edit profile biography
- Upload profile pictures
- View followers and following counts

### 📝 Post Management

- Create new posts
- Share text and images
- Edit existing posts
- Delete personal posts
- Display posts in chronological order

### ❤️ Social Interactions

- Like and unlike posts
- Add comments to posts
- Delete personal comments
- Follow and unfollow users
- View social interaction counts

### 🔎 User Search

- Search for registered users
- View search results
- Connect with other users

### 📊 Dashboard

- View total registered users
- View total posts
- Track likes and comments on your posts
- Explore the latest posts

## 🛠️ Technologies Used

| Technology | Purpose                |
| ---------- | ---------------------- |
| Python     | Backend Programming    |
| Django     | Web Framework          |
| HTML5      | Page Structure         |
| CSS3       | Styling and Layout     |
| JavaScript | Frontend Interactions  |
| SQLite     | Database               |
| Pillow     | Image Processing       |
| WhiteNoise | Static File Management |
| Vercel     | Deployment             |

## 📂 Project Structure

```text
CodeAlpha-ConnectHub/
│
├── ConnectHub/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── social/
│   ├── migrations/
│   ├── static/
│   │   └── social/
│   │       ├── css/
│   │       └── js/
│   │
│   ├── templates/
│   │   └── social/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── profile.html
│   │       ├── edit_profile.html
│   │       ├── create_post.html
│   │       ├── edit_post.html
│   │       └── search.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── signals.py
│   └── apps.py
│
├── screenshots/
├── manage.py
├── requirements.txt
├── vercel.json
├── db.sqlite3
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run ConnectHub locally.

**Step 1: Clone the Repository**

```bash
git clone https://github.com/PRAKASH-2012/CodeAlpha-ConnectHub.git
```

**Step 2: Navigate to the Project**

```bash
cd CodeAlpha-ConnectHub
```

**Step 3: Create a Virtual Environment**

```bash
python -m venv venv
```

**Step 4: Activate the Virtual Environment**

Windows:

```bash
venv\Scripts\activate
```

**Step 5: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Apply Database Migrations**

```bash
python manage.py migrate
```

**Step 7: Run the Development Server**

```bash
python manage.py runserver
```

**Step 8: Open in Browser**

```text
http://127.0.0.1:8000/
```

## 📸 Screenshots

### 🏠 Home Page



### 🔑 Login Page



### 📝 Registration Page



### 👤 Profile Page



### ❤️ Likes and Comments



### 🤝 Follow Page



## 🌍 Live Demo

**Explore ConnectHub:**

[https://connecthub-psi-flax.vercel.app/](https://connecthub-psi-flax.vercel.app/)

## 🗄️ Database Models

The application uses the following main models:

- **Profile:** Stores user biography and profile image.
- **Post:** Stores user posts, text content, and images.
- **Comment:** Stores comments associated with posts.
- **Like:** Tracks user likes on posts.
- **Follow:** Manages follower and following relationships.

Django's built-in User model is used for account management and authentication.

## 🚀 Future Enhancements

- Real-time messaging system.
- Push notifications.
- Stories and short video sharing.
- Post bookmarking.
- Advanced user recommendations.
- Real-time activity updates.
- Improved privacy and account settings.

## 🎓 Project Information

**Project Name:** ConnectHub – Social Media Platform

**Internship:** CodeAlpha

**Domain:** Full Stack Web Development

**Developer:** Prakash R.

**GitHub:** [https://github.com/PRAKASH-2012](https://github.com/PRAKASH-2012)

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## ⭐ Support

If you find this project interesting, please consider giving the repository a ⭐ star on GitHub.

Your support and feedback are appreciated!

---

\<p align="center">
&#x20; \<strong>Built with ❤️ by PRAKASH R.\</strong>
\</p>

\<p align="center">
&#x20; \<i>Connect • Share • Interact • Grow\</i>
\</p>
