import React, { useState } from 'react'
import axios from 'axios'
import { API_BASE_URL } from '../config'

function Upgrade() {
  const [isProcessing, setIsProcessing] = useState(false)
  const [message, setMessage] = useState('')
  const [isSuccess, setIsSuccess] = useState(false)

  const handlePayment = async (method) => {
    setIsProcessing(true)
    setMessage('')
    
    try {
      // Get user ID from localStorage or create one
      const userId = localStorage.getItem('userId') || 'demo_user'
      const userName = localStorage.getItem('userName') || 'Demo User'
      
      // Store user info if not exists
      if (!localStorage.getItem('userId')) {
        localStorage.setItem('userId', userId)
        localStorage.setItem('userName', userName)
      }
      
      const response = await axios.post(`${API_BASE_URL}/api/upgrade`, {
        telegram_id: userId,
        payment_method: method
      })
      
      if (response.data.success) {
        setMessage('✅ To\'lov muvaffaqiyatli! Siz PRO foydalanuvchisiz!')
        setIsSuccess(true)
      }
    } catch (error) {
      setMessage('❌ Xatolik yuz berdi. Iltimos qayta urinib ko\'ring.')
      setIsSuccess(false)
    } finally {
      setIsProcessing(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="container mx-auto px-6">
        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-4xl font-bold text-gray-800 mb-4">
              ⭐ PRO obunaga o'ting
            </h1>
            <p className="text-xl text-gray-600">
              Barcha premium imkoniyatlardan foydalaning
            </p>
          </div>
          
          <div className="grid md:grid-cols-2 gap-8 mb-8">
            {/* Free Plan */}
            <div className="bg-white rounded-lg p-8 shadow-md">
              <h2 className="text-2xl font-bold mb-4">🆓 Bepul</h2>
              <div className="text-3xl font-bold mb-4">0 so'm</div>
              <ul className="space-y-3 mb-6">
                <li className="flex items-center">
                  <span className="text-green-500 mr-2">✅</span>
                  3 AI so'rov/kun
                </li>
                <li className="flex items-center">
                  <span className="text-green-500 mr-2">✅</span>
                  5 ta asosiy dars
                </li>
                <li className="flex items-center">
                  <span className="text-green-500 mr-2">✅</span>
                  1 test/kun
                </li>
                <li className="flex items-center">
                  <span className="text-red-500 mr-2">❌</span>
                  Premium darslar
                </li>
              </ul>
              <button className="w-full bg-gray-300 text-gray-500 py-3 rounded-lg cursor-not-allowed">
                Joriy reja
              </button>
            </div>
            
            {/* PRO Plan */}
            <div className="bg-gradient-to-r from-purple-500 to-blue-500 text-white rounded-lg p-8 shadow-lg">
              <h2 className="text-2xl font-bold mb-4">⭐ PRO</h2>
              <div className="text-3xl font-bold mb-4">5,000 so'm/oy</div>
              <ul className="space-y-3 mb-6">
                <li className="flex items-center">
                  <span className="text-green-300 mr-2">✅</span>
                  Cheksiz AI so'rovlar
                </li>
                <li className="flex items-center">
                  <span className="text-green-300 mr-2">✅</span>
                  50+ premium dars
                </li>
                <li className="flex items-center">
                  <span className="text-green-300 mr-2">✅</span>
                  Cheksiz testlar
                </li>
                <li className="flex items-center">
                  <span className="text-green-300 mr-2">✅</span>
                  Rasmiy sertifikatlar
                </li>
                <li className="flex items-center">
                  <span className="text-green-300 mr-2">✅</span>
                  Premium qo'llab-quvvatlash
                </li>
              </ul>
            </div>
          </div>
          
          {/* Payment Methods */}
          <div className="bg-white rounded-lg p-8 shadow-md">
            <h3 className="text-2xl font-bold mb-6 text-center">To'lov usulini tanlang</h3>
            
            {message && (
              <div className={`p-4 rounded-lg mb-6 text-center ${isSuccess ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
                {message}
              </div>
            )}
            
            <div className="grid md:grid-cols-3 gap-4">
              <button
                onClick={() => handlePayment('click')}
                disabled={isProcessing}
                className="bg-blue-500 text-white py-4 px-6 rounded-lg font-semibold hover:bg-blue-600 transition-colors disabled:opacity-50"
              >
                {isProcessing ? '⏳ Kutilmoqda...' : '📱 Click bilan to\'lash'}
              </button>
              
              <button
                onClick={() => handlePayment('payme')}
                disabled={isProcessing}
                className="bg-green-500 text-white py-4 px-6 rounded-lg font-semibold hover:bg-green-600 transition-colors disabled:opacity-50"
              >
                {isProcessing ? '⏳ Kutilmoqda...' : '💳 Payme bilan to\'lash'}
              </button>
              
              <button
                onClick={() => handlePayment('uzcard')}
                disabled={isProcessing}
                className="bg-purple-500 text-white py-4 px-6 rounded-lg font-semibold hover:bg-purple-600 transition-colors disabled:opacity-50"
              >
                {isProcessing ? '⏳ Kutilmoqda...' : '🏦 UZCARD bilan to\'lash'}
              </button>
            </div>
            
            <p className="text-center text-gray-600 mt-6 text-sm">
              💡 Bu demo versiya. Haqiqiy to'lov tizimlari keyinroq ulanadi.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Upgrade