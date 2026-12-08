import { Routes, Route } from 'react-router-dom'

import AppLayout from './components/layout/AppLayout'
import RestaurantDiscovery from './pages/RestaurantDiscovery'
import RestaurantDetails from './pages/RestaurantDetails'
import Assistant from './pages/Assistant'
import Admin from './pages/Admin'

function App() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route path="/" element={<RestaurantDiscovery />} />
        <Route path="/restaurants/:id" element={<RestaurantDetails />} />
        <Route path="/assistant" element={<Assistant />} />
        <Route path="/admin" element={<Admin />} />
      </Route>
    </Routes>
  )
}

export default App