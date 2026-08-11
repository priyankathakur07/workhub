Why Modular Monolith?

We have one application and one deployment, but the code is divided into independent business modules.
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