
<script setup>
const steps = [
  {
    number: '01',
    icon: 'bi-search',
    title: 'Find Your Pitch',
    description: 'Discover nearby football pitches, compare prices, and choose the perfect place for your game.'
  },
  {
    number: '02',
    icon: 'bi-people-fill',
    title: 'Join or Create a Match',
    description: 'Join an existing match or create your own and invite other players to complete your team.'
  },
  {
    number: '03',
    icon: 'bi-trophy-fill',
    title: 'Play & Enjoy',
    description: 'Build your team, meet new players, and enjoy an unforgettable football experience.'
  }
]
</script>

<template>
  <section class="how-section">
    <div class="container">

      <div class="section-heading">
        <span class="section-tag">SIMPLE & EASY</span>
        <h2>How It <span>Works.</span></h2>
        <p>Getting your next football game ready has never been easier.</p>
      </div>

      <div class="row g-4">
        <div
          class="col-lg-4 col-md-6"
          v-for="step in steps"
          :key="step.number"
        >
          <div class="step-card">

            <div class="step-top">
              <span class="step-number">{{ step.number }}</span>
              <div class="step-icon">
                <i :class="`bi ${step.icon}`"></i>
              </div>
            </div>

            <h3>{{ step.title }}</h3>
            <p>{{ step.description }}</p>

            <div class="step-line"></div>

          </div>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.how-section {
  background: #101810;
  padding: 90px 0;
}

.section-heading {
  text-align: center;
  margin-bottom: 55px;
}

.section-tag {
  color: #39D353;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}

.section-heading h2 {
  color: #fff;
  font-size: 42px;
  font-weight: 900;
  margin: 12px 0;
}

.section-heading h2 span {
  color: #39D353;
}

.section-heading p {
  color: #A7B3A8;
  font-size: 14px;
}

.step-card {
  height: 100%;
  padding: 30px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 16px;
  transition: 0.35s ease;
}

.step-card:hover {
  transform: translateY(-8px);
  border-color: #39D353;
}

.step-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.step-number {
  color: #39D353;
  font-size: 30px;
  font-weight: 900;
  opacity: 0.7;
}

.step-icon {
  width: 55px;
  height: 55px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(57, 211, 83, 0.1);
  color: #39D353;
  border-radius: 12px;
  font-size: 23px;
}

.step-card h3 {
  color: #fff;
  font-size: 20px;
  font-weight: 800;
  margin-bottom: 13px;
}

.step-card p {
  color: #A7B3A8;
  font-size: 13px;
  line-height: 1.8;
  min-height: 70px;
  margin-bottom: 25px;
}

.step-line {
  width: 45px;
  height: 3px;
  background: #39D353;
  border-radius: 5px;
}

@media (max-width: 768px) {
  .how-section {
    padding: 65px 0;
  }

  .section-heading h2 {
    font-size: 34px;
  }
}
</style>
