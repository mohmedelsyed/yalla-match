
<script setup>
import { ref } from 'vue'
import { predictPlayerSkill } from '../services/mlService'
const emit = defineEmits(['skill-updated'])

const skills = ref({
  pace: 3,
  shooting: 3,
  passing: 3,
  dribbling: 3,
  defending: 3,
  physical: 3
})

const skillScore = ref(null)
const loading = ref(false)
const error = ref('')

const skillNames = {
  pace: 'Pace',
  shooting: 'Shooting',
  passing: 'Passing',
  dribbling: 'Dribbling',
  defending: 'Defending',
  physical: 'Physical'
}

async function predictSkill() {
  loading.value = true
  error.value = ''
  skillScore.value = null

  try {
skillScore.value = await predictPlayerSkill(skills.value)
emit('skill-updated', skillScore.value)  } catch (err) {
    error.value = err.message || 'Could not connect to ML API.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="skill-assessment">
    <div class="assessment-header">
      <h3>AI Player Skill Assessment</h3>
      <p>Rate your football skills from 1 to 5 stars.</p>
    </div>

    <div class="skills-list">
      <div
        v-for="(name, key) in skillNames"
        :key="key"
        class="skill-item"
      >
        <label :for="key">{{ name }}</label>

        <select :id="key" v-model.number="skills[key]">
          <option
            v-for="number in 5"
            :key="number"
            :value="number"
          >
            {{ number }} Stars
          </option>
        </select>
      </div>
    </div>

    <button
      class="predict-btn"
      @click="predictSkill"
      :disabled="loading"
    >
      {{ loading ? 'Calculating...' : 'Calculate My Skill Score' }}
    </button>

    <div v-if="skillScore !== null" class="result">
      <h4>Your AI Skill Score</h4>
      <div class="score">{{ Number(skillScore).toFixed(1) }}</div>
      <p>Predicted by Yalla Match AI</p>
    </div>

    <p v-if="error" class="error">
      {{ error }}
    </p>
  </section>
</template>

<style scoped>
.skill-assessment {
  background: #1c261f;
  border: 1px solid #354438;
  border-radius: 16px;
  padding: 25px;
  color: #fff;
}

.assessment-header h3 {
  color: #39d353;
  margin-bottom: 8px;
  font-size: 20px;
}

.assessment-header p {
  color: #a7b3a8;
  font-size: 14px;
}

.skills-list {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
  margin: 25px 0;
}

.skill-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.skill-item label {
  font-weight: 600;
  font-size: 14px;
}

.skill-item select {
  padding: 11px;
  border-radius: 8px;
  background: #101810;
  color: white;
  border: 1px solid #354438;
  outline: none;
}

.skill-item select:focus {
  border-color: #39d353;
}

.predict-btn {
  width: 100%;
  padding: 13px;
  background: #39d353;
  color: #101810;
  border: none;
  border-radius: 8px;
  font-weight: bold;
  cursor: pointer;
  transition: 0.3s;
}

.predict-btn:hover {
  background: #2cbd45;
}

.predict-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.result {
  text-align: center;
  margin-top: 25px;
  padding: 20px;
  background: #101810;
  border-radius: 12px;
}

.result h4 {
  color: #39d353;
  margin-bottom: 10px;
}

.score {
  font-size: 48px;
  font-weight: bold;
  color: #39d353;
}

.result p {
  color: #a7b3a8;
  margin-bottom: 0;
}

.error {
  color: #ff6b6b;
  margin-top: 15px;
  text-align: center;
}

@media (max-width: 600px) {
  .skills-list {
    grid-template-columns: 1fr;
  }
}
</style>
