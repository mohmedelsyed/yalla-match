
// import { createRouter, createWebHistory } from 'vue-router';

// import Home from '../views/Home.vue';

// import Login from '../views/auth/Login.vue';
// import Register from '../views/auth/Register.vue';

// import Pitches from '../views/pitches/Pitches.vue';
// import PitchDetails from '../views/pitches/PitchDetails.vue';
// import MyBookings from '../views/pitches/MyBookings.vue';

// import Profile from '../views/player/Profile.vue';
// import Friends from '../views/player/Friends.vue';

// import ManagerDashboard from '../views/manager/ManagerDashboard.vue';

// const routes = [
//   {
//     path: '/',
//     name: 'Home',
//     component: Home,
//     meta: { layout: 'main', title: 'Home' }
//   },
//   {
//     path: '/manager/dashboard',
//     name: 'ManagerDashboard',
//     component: ManagerDashboard,
//     meta: { layout: 'main', title: 'Manager Dashboard' }
//   },
//   {
//     path: '/friends',
//     name: 'Friends',
//     component: Friends,
//     meta: { layout: 'main', title: 'Friends' }
//   },
//   {
//     path: '/login',
//     name: 'Login',
//     component: Login,
//     meta: { layout: 'auth', title: 'Login' }
//   },
//   {
//     path: '/register',
//     name: 'Register',
//     component: Register,
//     meta: { layout: 'auth', title: 'Register' }
//   },
//   {
//     path: '/pitches',
//     name: 'Pitches',
//     component: Pitches,
//     meta: { layout: 'main', title: 'Pitches' }
//   },
//   {
//     path: '/pitches/:id',
//     name: 'PitchDetails',
//     component: PitchDetails,
//     meta: { layout: 'main', title: 'Pitch Details' }
//   },
//   {
//     path: '/my-bookings',
//     name: 'MyBookings',
//     component: MyBookings,
//     meta: { layout: 'main', title: 'My Bookings' }
//   },
//   {
//     path: '/profile',
//     name: 'Profile',
//     component: Profile,
//     meta: { layout: 'main', title: 'Player Profile' }
//   },
//   {
//     path: '/:pathMatch(.*)*',
//     redirect: '/'
//   }
// ];

// const router = createRouter({
//   history: createWebHistory(),
//   routes,
//   scrollBehavior() {
//     return { top: 0 };
//   }
// });

// router.afterEach((to) => {
//   const pageTitle = to.meta?.title
//     ? `${to.meta.title} | Yalla Match`
//     : 'Yalla Match';

//   document.title = pageTitle;
// });

// export default router;

















import { createRouter, createWebHistory } from 'vue-router'

import Home from '../views/Home.vue'
import Login from '../views/auth/Login.vue'
import Register from '../views/auth/Register.vue'
import Pitches from '../views/pitches/Pitches.vue'
import PitchDetails from '../views/pitches/PitchDetails.vue'
import MyBookings from '../views/pitches/MyBookings.vue'
import Profile from '../views/player/Profile.vue'
import Friends from '../views/player/Friends.vue'
import ManagerDashboard from '../views/manager/ManagerDashboard.vue'

// Matches
import Matches from '../views/matches/Matches.vue'
import MatchDetails from '../views/matches/MatchDetails.vue'
import CreateMatch from '../views/matches/CreateMatch.vue'
import TeamFormation from '../views/matches/TeamFormation.vue'
import RatePlayers from '../views/matches/RatePlayers.vue'

//manager
import AddPitch from '../views/manager/AddPitch.vue'
import ManagePitch from '../views/manager/ManagePitch.vue'


const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: { layout: 'main', title: 'Home' }
  },
  {
    path: '/manager/dashboard',
    name: 'ManagerDashboard',
    component: ManagerDashboard,
    meta: { layout: 'main', title: 'Manager Dashboard' }
  },

//manager routes
{
  path: '/manager/add-pitch',
  component: AddPitch
},


{
  path: '/manager/manage-pitch/:id',
  name: 'ManagePitch',
  component: ManagePitch,
  meta: { layout: 'main', title: 'Manage Pitch' }
},

  {
    path: '/friends',
    name: 'Friends',
    component: Friends,
    meta: { layout: 'main', title: 'Friends' }
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { layout: 'auth', title: 'Login' }
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: { layout: 'auth', title: 'Register' }
  },
  {
    path: '/pitches',
    name: 'Pitches',
    component: Pitches,
    meta: { layout: 'main', title: 'Pitches' }
  },
  {
    path: '/pitches/:id',
    name: 'PitchDetails',
    component: PitchDetails,
    meta: { layout: 'main', title: 'Pitch Details' }
  },
  {
    path: '/my-bookings',
    name: 'MyBookings',
    component: MyBookings,
    meta: { layout: 'main', title: 'My Bookings' }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: { layout: 'main', title: 'Player Profile' }
  },

  // Matches routes
  {
    path: '/matches',
    name: 'Matches',
    component: Matches,
    meta: { layout: 'main', title: 'Matches' }
  },
  {
    path: '/matches/:id',
    name: 'MatchDetails',
    component: MatchDetails,
    meta: { layout: 'main', title: 'Match Details' }
  },
  {
    path: '/create-match',
    alias: '/matches/create',
    name: 'CreateMatch',
    component: CreateMatch,
    meta: { layout: 'main', title: 'Create Match' }
  },
  {
    path: '/matches/:id/formation',
    name: 'TeamFormation',
    component: TeamFormation,
    meta: { layout: 'main', title: 'Team Formation' }
  },

  {
  path: '/matches/:id/rate',
  name: 'RatePlayers',
  component: RatePlayers,
  meta: { layout: 'main', title: 'Rate Players' }
},

  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  }
})

router.afterEach((to) => {
  const pageTitle = to.meta?.title
    ? `${to.meta.title} | Yalla Match`
    : 'Yalla Match'

  document.title = pageTitle
})

export default router

