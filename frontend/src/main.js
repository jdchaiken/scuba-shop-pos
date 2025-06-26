// frontend/src/main.js
import { createApp } from "vue";
import App from "./App.vue";
import router from "./router";
import { createPinia } from "pinia";

const app = createApp(App);
app.use(createPinia());
app.use(router);
app.mount("#app");

// Online sync handler
import axios from "axios";
import { getOfflineActions, clearOfflineActions } from "./services/sync";

window.addEventListener("online", async () => {
  const actions = await getOfflineActions();
  if (actions.length > 0) {
    try {
      await axios.post("http://localhost:8000/api/sync/", actions);
      await clearOfflineActions();
      alert("Offline data synced!");
    } catch (err) {
      console.error("Sync failed:", err);
    }
  }
});
