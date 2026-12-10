# 🌐 ConnectHub – Social Media Platform

<p align="center">
  A Django-based social networking platform to connect, share, and interact.
</p>

<p align="center">
  ![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
  ![Django](https://img.shields.io/badge/Django-Web_Framework-green?logo=django)
  ![Database](https://img.shields.io/badge/Database-SQLite-blue)
  ![Internship](https://img.shields.io/badge/Internship-CodeAlpha-orange)
</p>

## 📌 Project Overview

**ConnectHub** is a full-stack social media web application developed using Python and the Django framework.

The platform allows users to create accounts, manage their profiles, share posts, upload images, connect with other users, like posts, and interact through comments.

ConnectHub aims to provide a simple and interactive environment where users can communicate and build social connections.

## 🎯 Objectives

- Develop a functional social networking application.
- Implement user authentication and profile management.
- Enable users to create and share posts.
- Provide interactive features such as likes and comments.
- Allow users to follow and connect with others.
- Build a responsive and user-friendly interface.

## ✨ Key Features

### 🔐 1. User Authentication
- User Registration
- User Login and Logout
- Password Validation
- Protected User Pages

### 👤 2. Profile Management
- View User Profiles
- Edit Username and Email
- Update Profile Biography
- Upload Profile Pictures
- Display Followers and Following Counts

### 📝 3. Post Management
- Create Text Posts
- Upload Images with Posts
- Edit Existing Posts
- Delete Personal Posts
- Display Posts in Latest-First Order

### ❤️ 4. Social Interactions
- Like and Unlike Posts
- Add Comments
- Delete Personal Comments
- Follow and Unfollow Users
- Display Like and Comment Counts

### 🔎 5. User Search
- Search Users by Username
- View Matching Profiles
- Connect with Other Users

### 📊 6. Dashboard
- Display Total Registered Users
- Display Total Posts
- Track Likes on Your Posts
- Track Comments on Your Posts

## 🛠️ Technologies Used

| Technology | Description |
|---|---|
| Python | Backend Programming |
| Django | Backend Web Framework |
| HTML5 | Frontend Structure |
| CSS3 | Styling |
| JavaScript | Frontend Interactions |
| SQLite | Database Management |
| Pillow | Image Processing |
| WhiteNoise | Static File Handling |
| Vercel | Deployment Configuration |

## 🏗️ Project Architecture

```text
CodeAlpha-ConnectHub/
│
├── ConnectHub/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── social/
│   ├── migrations/
│   ├── templates/
│   │   └── social/
│   ├── static/
│   │   └── social/
│   │       ├── css/
│   │       └── js/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── signals.py
│   └── apps.py
│
├── manage.py
├── requirements.txt
├── vercel.json
└── README.md
```

## 🗄️ Database Models

The application uses Django ORM with SQLite as its configured database.

| Model | Description |
|---|---|
| User | Manages user authentication and account information. |
| Profile | Stores biography and profile picture. |
| Post | Stores text and image posts. |
| Comment | Stores comments associated with posts. |
| Like | Maintains post-like records. |
| Follow | Manages follower and following relationships. |

## ⚙️ Installation and Setup

Follow these instructions to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/PRAKASH-2012/CodeAlpha-ConnectHub.git
```

### Step 2: Open the Project Folder

```bash
cd CodeAlpha-ConnectHub
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Access the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 📸 Screenshots

Add your actual project screenshots in this section.

## 🚀 Future Enhancements

- Real-Time Chat and Messaging
- Notification System
- Post Bookmarking
- Stories and Video Sharing
- Advanced User Search
- Improved Privacy Settings

## 🎓 Internship Details

| Category | Details |
|---|---|
| Project Name | ConnectHub |
| Organization | CodeAlpha |
| Domain | Full Stack Development |
| Project Type | Web Application |
| Backend | Python Django |
| Developer | Prakash R. |

## 👨‍💻 Developer

**Prakash R.**

- GitHub: [PRAKASH-2012](https://github.com/PRAKASH-2012)
- Project Repository: [CodeAlpha-ConnectHub](https://github.com/PRAKASH-2012/CodeAlpha-ConnectHub)

## 📜 License

This project is intended for educational and learning purposes.

## ⭐ Show Your Support

If you find this project useful or interesting, consider giving this repository a ⭐ Star.

---

<p align="center">
  <strong>Developed with ❤️ by PRAKASH R.</strong>
</p>

<p align="center">
  Connect • Share • Interact • Grow
</p>
