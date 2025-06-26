<!-- frontend/src/views/TripList.vue -->
<template>
    <div>
        <h1>Available Trips</h1>
        <ul>
            <li v-for="trip in trips" :key="trip.id">
                <h3>{{ trip.name }}</h3>
                <p>Date: {{ trip.date }}</p>
                <p>Time: {{ trip.time }}</p>
                <p>Location: {{ trip.location }}</p>
                <p>Type: {{ trip.trip_type }}</p>
                <p>Price: ${{ trip.price }}</p>
                <button @click="bookTrip(trip.id)">Book Trip</button>
            </li>
        </ul>
        <StripeCheckout />
    </div>
</template>

<script>
import axios from 'axios';
import { addOfflineAction } from '../services/sync.js';
import StripeCheckout from '../components/StripeCheckout.vue';

export default {
    components: { StripeCheckout },
    data() {
        return {
            trips: [],
        };
    },
    async created() {
        try {
            const res = await axios.get('http://localhost:8000/api/trips/');
            this.trips = res.data;
        } catch (error) {
            console.error('Error fetching trips:', error);
        }
    },
    methods: {
        async bookTrip(tripId) {
            try {
                await axios.post('http://localhost:8000/api/trip-bookings/', { trip: tripId });
                alert('Trip booked successfully.');
            } catch (error) {
                if (!error.response) {
                    // Network error, save offline
                    await addOfflineAction({ type: 'trip-booking', payload: { trip: tripId, user: 1 } }); // Replace '1' with actual user ID if available
                    alert('Network error. Trip booking saved offline and will sync when online.');
                } else {
                    console.error('Error booking trip:', error);
                    alert('Failed to book trip.');
                }
            }
        }
    }
};
</script>

<style scoped>
h1 {
    text-align: center;
    margin-bottom: 20px;
}

ul {
    list-style: none;
    padding: 0;
}

li {
    border: 1px solid #ccc;
    padding: 15px;
    margin-bottom: 10px;
}

button {
    padding: 10px;
    background-color: #28a745;
    color: white;
    border: none;
    cursor: pointer;
}

button:hover {
    background-color: #218838;
}
</style>