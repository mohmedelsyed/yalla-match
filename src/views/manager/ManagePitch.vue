
<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

const route = useRoute()
const router = useRouter()

const defaultPitches = [
  {
    id: 1,
    name: 'Champions Arena',
    location: 'New Damietta',
    price: 500,
    status: 'Active',
    bookings: 12
  },
  {
    id: 2,
    name: 'Green Field',
    location: 'Damietta City',
    price: 400,
    status: 'Active',
    bookings: 9
  },
  {
    id: 3,
    name: 'Football Stars',
    location: 'Ras El Bar',
    price: 600,
    status: 'Inactive',
    bookings: 7
  }
]

const pitchId = Number(route.params.id)

let savedPitches = []

try {
  savedPitches = JSON.parse(
    localStorage.getItem('managerPitches') || '[]'
  )
} catch (error) {
  savedPitches = []
}

const existingPitch =
  savedPitches.find(pitch => pitch.id === pitchId) ||
  defaultPitches.find(pitch => pitch.id === pitchId)

const pitch = ref(
  existingPitch ? { ...existingPitch } : null
)

function updatePitch() {
  if (!pitch.value) return

  if (
    !pitch.value.name.trim() ||
    !pitch.value.location.trim() ||
    !pitch.value.price ||
    Number(pitch.value.price) <= 0
  ) {
    alert('Please fill in all fields correctly.')
    return
  }

  let saved = []

  try {
    saved = JSON.parse(
      localStorage.getItem('managerPitches') || '[]'
    )
  } catch (error) {
    saved = []
  }

  const index = saved.findIndex(
    item => item.id === pitchId
  )

  const updatedPitch = {
    ...pitch.value,
    price: Number(pitch.value.price)
  }

  if (index !== -1) {
    saved[index] = updatedPitch
  } else {
    saved.push(updatedPitch)
  }

  localStorage.setItem(
    'managerPitches',
    JSON.stringify(saved)
  )

  alert('Pitch updated successfully!')

  router.push('/manager/dashboard')
}
</script>

<template>
  <Navbar />

  <main class="manage-pitch-page">
    <div class="container">
      <div v-if="pitch" class="form-card">

        <span class="section-label">VENUE MANAGEMENT</span>

        <h1>Manage <span>Pitch</span></h1>

        <p class="subtitle">
          Update your football pitch information.
        </p>

        <form @submit.prevent="updatePitch">

          <div class="form-group">
            <label>Pitch Name</label>
            <input
              v-model="pitch.name"
              type="text"
              placeholder="Enter pitch name"
            />
          </div>

          <div class="form-group">
            <label>Location</label>
            <input
              v-model="pitch.location"
              type="text"
              placeholder="Enter pitch location"
            />
          </div>

          <div class="form-group">
            <label>Price Per Hour (EGP)</label>
            <input
              v-model="pitch.price"
              type="number"
              min="1"
              placeholder="Enter price"
            />
          </div>

          <div class="form-group">
            <label>Status</label>
            <select v-model="pitch.status">
              <option value="Active">Active</option>
              <option value="Inactive">Inactive</option>
            </select>
          </div>

          <div class="form-actions">
            <button
              type="button"
              class="cancel-btn"
              @click="router.push('/manager/dashboard')"
            >
              Cancel
            </button>

            <button type="submit" class="submit-btn">
              <i class="bi bi-check-lg"></i>
              Save Changes
            </button>
          </div>

        </form>
      </div>

      <div v-else class="form-card">
        <h2>Pitch Not Found</h2>
        <p class="subtitle">
          This pitch does not exist.
        </p>
        <button
          class="submit-btn"
          @click="router.push('/manager/dashboard')"
        >
          Back to Dashboard
        </button>
      </div>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.manage-pitch-page {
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
