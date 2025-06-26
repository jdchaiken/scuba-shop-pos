<!-- frontend/src/components/StripeCheckout.vue -->
<!-- Important: Replace "pk_test_YOUR_PUBLISHABLE_KEY_HERE" with your actual Stripe publishable key -->
<template>
    <div>
        <h3>Checkout</h3>
        <form id="payment-form" @submit.prevent="handleSubmit">
            <div id="card-element"></div>
            <button type="submit" id="submit">Pay ${{ amount }}</button>
        </form>
        <p v-if="message">{{ message }}</p>
    </div>
</template>

<script>
import { loadStripe } from "@stripe/stripe-js";
import axios from 'axios';

export default {
    data() {
        return {
            stripe: null,
            card: null,
            amount: 100.00, // Adjust as needed
            message: '',
        };
    },
    async mounted() {
        this.stripe = await loadStripe("pk_test_YOUR_PUBLISHABLE_KEY_HERE"); // Replace with your key
        const elements = this.stripe.elements();
        this.card = elements.create("card");
        this.card.mount("#card-element");
    },
    methods: {
        async handleSubmit() {
            try {
                const res = await axios.post('http://localhost:8000/api/create-payment-intent/', { amount: this.amount });
                const clientSecret = res.data.clientSecret;
                const result = await this.stripe.confirmCardPayment(clientSecret, {
                    payment_method: {
                        card: this.card,
                    },
                });

                if (result.error) {
                    this.message = result.error.message;
                } else if (result.paymentIntent.status === "succeeded") {
                    this.message = "Payment successful!";
                    // Optionally, notify backend or update UI
                }
            } catch (error) {
                console.error('Payment failed:', error);
                this.message = 'Payment failed. Please try again.';
            }
        }
    }
};
</script>

<style scoped>
#card-element {
    margin: 20px 0;
    padding: 10px;
    border: 1px solid #ccc;
}

button {
    padding: 10px;
    font-size: 1em;
    background-color: #28a745;
    color: white;
    border: none;
    cursor: pointer;
}

button:hover {
    background-color: #218838;
}

p {
    margin-top: 10px;
    color: red;
}
</style>