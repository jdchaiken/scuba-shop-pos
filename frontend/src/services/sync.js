// frontend/src/services/sync.js
import { openDB } from "idb";

const DB_NAME = "scuba-pos";
const STORE_NAME = "offline-queue";

export async function initDB() {
  return openDB(DB_NAME, 1, {
    upgrade(db) {
      if (!db.objectStoreNames.contains(STORE_NAME)) {
        db.createObjectStore(STORE_NAME, { keyPath: "id", autoIncrement: true });
      }
    },
  });
}

export async function addOfflineAction(action) {
  const db = await initDB();
  await db.add(STORE_NAME, action);
}

export async function getOfflineActions() {
  const db = await initDB();
  return await db.getAll(STORE_NAME);
}

export async function clearOfflineActions() {
  const db = await initDB();
  await db.clear(STORE_NAME);
}
