// frontend/src/router/index.js
import { createRouter, createWebHistory } from "vue-router";
import Login from "../views/Login.vue";
import TripList from "../views/TripList.vue";
import AdminDashboard from "../views/AdminDashboard.vue";
import Profile from "../views/Profile.vue";
import CourseList from "../views/CourseList.vue";
import { useAuthStore } from "../store/auth";

const routes = [
  { path: "/", component: TripList, name: "Home" },
  { path: "/login", component: Login, name: "Login" },
  { path: "/admin", component: AdminDashboard, name: "AdminDashboard", meta: { requiresAuth: true, role: "staff" } },
  { path: "/profile", component: Profile, name: "Profile", meta: { requiresAuth: true } },
  { path: "/courses", component: CourseList, name: "CourseList", meta: { requiresAuth: true } },
  // Add more routes as needed
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const auth = useAuthStore();

  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    return next({ name: "Login" });
  }

  if (to.meta.role && to.meta.role !== auth.role) {
    return next({ name: "Home" });
  }

  return next();
});

export default router;
