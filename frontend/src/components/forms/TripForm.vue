<!-- frontend/src/components/forms/TripForm.vue -->
<template>
    <form @submit.prevent="saveTrip">
        <div>
            <label for="name">Trip Name:</label>
            <input v-model="trip.name" id="name" required />
        </div>
        <div>
            <label for="date">Date:</label>
            <input v-model="trip.date" id="date" type="date" required />
        </div>
        <div>
            <label for="time">Time:</label>
            <input v-model="trip.time" id="time" type="time" required />
        </div>
        <div>
            <label for="location">Location:</label>
            <input v-model="trip.location" id="location" required />
        </div>
        <div>
            <label for="trip_type">Trip Type:</label>
            <select v-model="trip.trip_type" id="trip_type" required>
                <option value="FUN DIVE">Fun Dive</option>
                <option value="DISCOVERY">Discover Scuba</option>
                <option value="CERTIFIED TRAINING">Cert. Training</option>
            </select>
        </div>
        <div>
            <label for="max_customers">Max Customers:</label>
            <input v-model.number="trip.max_customers" id="max_customers" type="number" min="1" required />
        </div>
        <div>
            <label for="price">Price ($):</label>
            <input v-model.number="trip.price" id="price" type="number" min="0" step="0.01" required />
        </div>
        <button type="submit">Save Trip</button>
    </form>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../../services/sync';

export default {
    data() {
        return {
            trip: {
                name: '',
                date: '',
                time: '',
                location: '',
                trip_type: 'FUN DIVE',
                max_customers: 1,
                price: 0.00,
            },
        };
    },
    methods: {
        async saveTrip() {
            try {
                await axios.post('http://localhost:8000/api/trips/', this.trip);
                alert('Trip saved successfully.');
                this.resetForm();
            } catch (error) {
                if (!error.response) {
                    // Network error, save offline
                    await addOfflineAction({ type: 'trip', payload: this.trip });
                    alert('Network error. Trip saved offline and will sync when online.');
                    this.resetForm();
                } else {
                    console.error('Error saving trip:', error);
                    alert('Failed to save trip.');
                }
            }
        },
        resetForm() {
            this.trip = {
                name: '',
                date: '',
                time: '',
                location: '',
                trip_type: 'FUN DIVE',
                max_customers: 1,
                price: 0.00,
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
select {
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