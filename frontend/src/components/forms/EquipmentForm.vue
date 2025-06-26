<!-- frontend/src/components/forms/EquipmentForm.vue -->
<template>
  <form @submit.prevent="saveEquipment">
    <div>
      <label for="name">Equipment Name:</label>
      <input v-model="equipment.name" id="name" required />
    </div>
    <div>
      <label for="product">Product:</label>
      <select v-model="equipment.product" id="product">
        <option :value="null">None</option>
        <option v-for="product in products" :key="product.id" :value="product.id">
          {{ product.name }}
        </option>
      </select>
    </div>
    <div>
      <label for="serial_number">Serial Number:</label>
      <input v-model="equipment.serial_number" id="serial_number" required />
    </div>
    <div>
      <label for="is_rentable">Is Rentable:</label>
      <input type="checkbox" v-model="equipment.is_rentable" id="is_rentable" />
    </div>
    <div>
      <label for="notes">Notes:</label>
      <textarea v-model="equipment.notes" id="notes"></textarea>
    </div>
    <button type="submit">Save Equipment</button>
  </form>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../../services/sync';

export default {
  data() {
    return {
      equipment: {
        name: '',
        product: null,
        serial_number: '',
        is_rentable: true,
        notes: '',
      },
      products: [],
    };
  },
  async created() {
    try {
      const res = await axios.get('http://localhost:8000/api/products/');
      this.products = res.data;
    } catch (error) {
      console.error('Error fetching products:', error);
    }
  },
  methods: {
    async saveEquipment() {
      try {
        await axios.post('http://localhost:8000/api/equipment/', this.equipment);
        alert('Equipment saved successfully.');
        this.resetForm();
      } catch (error) {
        if (!error.response) {
          // Network error, save offline
          await addOfflineAction({ type: 'equipment', payload: this.equipment });
          alert('Network error. Equipment saved offline and will sync when online.');
          this.resetForm();
        } else {
          console.error('Error saving equipment:', error);
          alert('Failed to save equipment.');
        }
      }
    },
    resetForm() {
      this.equipment = {
        name: '',
        product: null,
        serial_number: '',
        is_rentable: true,
        notes: '',
      };
    }
  }
};
</script>

<style scoped>
form {
  display: flex;
  flex-direction: column;
}

div {
  margin-bottom: 10px;
}

label {
  margin-bottom: 5px;
}

input,
select,
textarea {
  padding: 5px;
  font-size: 1em;
}

button {
  padding: 10px;
  font-size: 1em;
  background-color: #0077cc;
  color: white;
  border: none;
  cursor: pointer;
}

button:hover {
  background-color: #005fa3;
}
</style>