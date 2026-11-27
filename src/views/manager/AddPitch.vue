
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

const router = useRouter()

const name = ref('')
const location = ref('')
const price = ref('')
const status = ref('Active')

function addPitch() {
  if (!name.value || !location.value || !price.value) {
    alert('Please fill in all fields.')
    return
  }

  const savedPitches = JSON.parse(
    localStorage.getItem('managerPitches') || '[]'
  )

  savedPitches.push({
    id: Date.now(),
    name: name.value,
    location: location.value,
    price: Number(price.value),
    status: status.value,
    bookings: 0
  })

  localStorage.setItem(
    'managerPitches',
    JSON.stringify(savedPitches)
  )

  alert('Pitch added successfully!')

  router.push('/manager/dashboard')
}
</script>

<template>
  <Navbar />

  <main class="add-pitch-page">
    <div class="container">
      <div class="form-card">

        <span class="section-label">VENUE MANAGEMENT</span>

        <h1>Add New <span>Pitch</span></h1>

        <p class="subtitle">
          Add a new football pitch to your venue.
        </p>

        <form @submit.prevent="addPitch">

          <div class="form-group">
            <label>Pitch Name</label>
            <input
              v-model="name"
              type="text"
              placeholder="Enter pitch name"
            />
          </div>

          <div class="form-group">
            <label>Location</label>
            <input
              v-model="location"
              type="text"
              placeholder="Enter pitch location"
            />
          </div>

          <div class="form-group">
            <label>Price Per Hour (EGP)</label>
            <input
              v-model="price"
              type="number"
              min="1"
              placeholder="Enter price"
            />
          </div>

          <div class="form-group">
            <label>Status</label>
            <select v-model="status">
              <option value="Active">Active</option>
              <option value="Inactive">Inactive</option>
            </select>
          </div>

          <div class="form-actions">
            <button type="button" class="cancel-btn"
              @click="router.push('/manager/dashboard')">
              Cancel
            </button>

            <button type="submit" class="submit-btn">
              <i class="bi bi-plus-lg"></i>
              Add Pitch
            </button>
          </div>

        </form>
      </div>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.add-pitch-page {
  min-height: 100vh;
  background: #101810;
  color: white;
  padding: 55px 0 80px;
}

.form-card {
  max-width: 650px;
  margin: auto;
  padding: 35px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 15px;
}

.section-label {
  color: #39D353;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}

h1 {
  font-size: 32px;
  font-weight: 800;
  margin: 12px 0;
}

h1 span {
  color: #39D353;
}

.subtitle {
  color: #A7B3A8;
  margin-bottom: 30px;
}

.form-group {
  margin-bottom: 22px;
}

.form-group label {
  display: block;
  margin-bottom: 9px;
  font-size: 13px;
  font-weight: 700;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 13px;
  background: #101810;
  color: white;
  border: 1px solid #354438;
  border-radius: 8px;
  outline: none;
}

.form-group input:focus,
.form-group select:focus {
  border-color: #39D353;
}

.form-group select option {
  background: #1C261F;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 30px;
}

.cancel-btn,
.submit-btn {
  padding: 12px 20px;
  border-radius: 8px;
  font-weight: 700;
  cursor: pointer;
}

.cancel-btn {
  background: transparent;
  border: 1px solid #354438;
  color: white;
}

.submit-btn {
  background: #39D353;
  border: none;
  color: #101810;
}

@media (max-width: 576px) {
  .form-card {
    padding: 22px;
  }
}
</style>
