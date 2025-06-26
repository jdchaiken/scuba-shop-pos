scuba-shop-pos/
├── backend/
│   ├── Dockerfile
│   ├── manage.py
│   ├── requirements.txt
│   ├── scuba_pos/
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── store/
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── serializers.py
│       ├── api.py
│       ├── api_views.py
│       ├── permissions.py
│       ├── views.py
│       ├── urls.py
│       └── migrations/
│           └── __init__.py
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── assets/
│       ├── components/
│       │   ├── auth/
│       │   │   └── Login.vue
│       │   ├── forms/
│       │   │   ├── CourseForm.vue
│       │   │   ├── DocumentUpload.vue
│       │   │   ├── EquipmentForm.vue
│       │   │   └── TripForm.vue
│       │   └── StripeCheckout.vue
│       ├── router/
│       │   └── index.js
│       ├── store/
│       │   └── auth.js
│       ├── views/
│       │   ├── AdminDashboard.vue
│       │   ├── CourseList.vue
│       │   ├── Dashboard.vue
│       │   ├── Profile.vue
│       │   ├── TripList.vue
│       │   └── Login.vue
│       ├── App.vue
│       └── main.js
├── nginx/
│   └── nginx.conf
├── .github/
│   └── workflows/
│       └── docker-deploy.yml
├── docker-compose.yml
├── docker-compose.prod.yml
├── deploy.sh
├── .env.example
└── README.md