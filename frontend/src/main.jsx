import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'

//--- Pages ---//
import ChattingPage from './pages/ChattingPage.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <ChattingPage />
  </StrictMode>,
)
