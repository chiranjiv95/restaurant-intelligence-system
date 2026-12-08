import { useParams } from 'react-router-dom'

function RestaurantDetails() {
  const { id } = useParams<{ id: string }>()

  return <h1 className="text-2xl font-bold">Restaurant Details: {id}</h1>
}

export default RestaurantDetails