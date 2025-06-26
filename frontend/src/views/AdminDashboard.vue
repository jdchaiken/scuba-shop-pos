<!-- frontend/src/views/AdminDashboard.vue -->
<template>
    <div>
        <h1>Admin Dashboard</h1>
        <TripForm />
        <CourseForm />
        <EquipmentForm />
        <!-- Add more forms as needed -->
    </div>
</template>

<script>
import TripForm from '../components/forms/TripForm.vue';
import CourseForm from '../components/forms/CourseForm.vue';
import EquipmentForm from '../components/forms/EquipmentForm.vue';

export default {
    components: { TripForm, CourseForm, EquipmentForm }
};
</script>

<style scoped>
h1 {
    text-align: center;
    margin-bottom: 20px;
}
</style>