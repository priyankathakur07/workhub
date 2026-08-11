workhub

Why Modular Monolith?

We have one application and one deployment, but the code is divided into independent business modules.

1.1 Purpose
This Software Requirements Specification (SRS) defines the functional and non-functional
requirements for WorkHub, a Team Collaboration Platform.

The objective of this project is to build a scalable backend application that enables
organizations to manage users, projects, tasks, documents, and collaboration workflows
through REST APIs.

The project is intended to simulate a real-world software development environment
where the development team is responsible for analyzing requirements, designing the
architecture, creating the database schema, implementing APIs, and documenting the
system.


workhub/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   │
│   ├── dependencies/
│   │   └── auth.py
│   │
│   └── modules/
│       ├── auth/
│       │   ├── router.py
│       │   ├── schemas.py
│       │   ├── service.py
│       │   └── models.py
│       │
│       └── users/
│           ├── router.py
│           ├── schemas.py
│           ├── service.py
│           └── models.py
│
└── tests/