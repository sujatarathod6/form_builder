import React from 'react'
import ReactDOM from 'react-dom/client'
import './styles/index.css'

function App() {
  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          Form Builder Platform
        </h1>
        <p className="text-gray-600 mb-8">
          Service-Oriented Architecture
        </p>
        <div className="space-y-2">
          <p className="text-sm text-gray-500">✅ Gateway Running</p>
          <p className="text-sm text-gray-500">✅ Services Connected</p>
          <p className="text-sm text-gray-500">✅ Ready to Build!</p>
        </div>
      </div>
    </div>
  )
}

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
