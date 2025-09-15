import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { API_BASE_URL } from '../config'

function Dashboard() {
  const [user, setUser] = useState(null)
  const [lessons, setLessons] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Get user from localStorage or create demo user
    const userId = localStorage.getItem('userId') || 'demo_user'
    const userName = localStorage.getItem('userName') || 'Demo User'
    
    // If no user stored, create one
    if (!localStorage.getItem('userId')) {
      localStorage.setItem('userId', userId)
      localStorage.setItem('userName', userName)
    }
    
    // Fetch real user data
    fetchUserData(userId)
    
    // Fetch lessons
    fetchLessons(userId)
  }, [])

  const fetchUserData = async (userId) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/user/${userId}`)
      setUser(response.data)
    } catch (error) {
      console.error('Error fetching user:', error)
      // If user doesn't exist, register them
      try {
        const registerResponse = await axios.post(`${API_BASE_URL}/api/auth/register`, {
          telegram_id: userId,
          username: localStorage.getItem('userName') || 'Demo User'
        })
        setUser(registerResponse.data)
      } catch (registerError) {
        console.error('Error registering user:', registerError)
        // Fallback to mock data
        setUser({
          username: localStorage.getItem('userName') || 'Demo User',
          plan_type: 'free',
          daily_ai_queries: 0,
          daily_tests_taken: 0
        })
      }
    }
  }

  const fetchLessons = async (userId) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/lessons?telegram_id=${userId}`)
      setLessons(response.data.lessons || [])
    } catch (error) {
      console.error('Error fetching lessons:', error)
      // Mock lessons for demonstration
      setLessons([
        { id: 1, title: 'Python dasturlash asoslari', category: 'Dasturlash', is_pro_only: false },
        { id: 2, title: 'AI va Machine Learning kirish', category: 'AI', is_pro_only: false },
        { id: 3, title: 'Web scraping bilan ma\'lumot yig\'ish', category: 'Dasturlash', is_pro_only: true },
        { id: 4, title: 'Telegram bot yaratish', category: 'Dasturlash', is_pro_only: true },
        { id: 5, title: 'Neural Networks chuqur o\'rganish', category: 'AI', is_pro_only: true }
      ])
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-500 mx-auto mb-4"></div>
          <p className="text-gray-600">Yuklanmoqda...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-6">
        <div className="max-w-6xl mx-auto">
          {/* Header */}
          <div className="bg-white rounded-lg p-6 shadow-md mb-8">
            <div className="flex justify-between items-center">
              <div>
                <h1 className="text-3xl font-bold text-gray-800">
                  Xush kelibsiz, {user?.username || 'Foydalanuvchi'}! 👋
                </h1>
                <p className="text-gray-600">
                  Sizning rejangiz: 
                  <span className={`ml-2 px-3 py-1 rounded-full text-sm font-semibold ${
                    user?.plan_type === 'pro' 
                      ? 'bg-purple-100 text-purple-800' 
                      : 'bg-gray-100 text-gray-800'
                  }`}>
                    {user?.plan_type === 'pro' ? '⭐ PRO' : '🆓 Bepul'}
                  </span>
                </p>
              </div>
              <div className="text-right">
                <div className="text-sm text-gray-600">Bugungi AI so'rovlar</div>
                <div className="text-2xl font-bold text-purple-600">
                  {user?.daily_ai_queries || 0}
                  {user?.plan_type !== 'pro' && '/3'}
                </div>
              </div>
            </div>
          </div>
          
          {/* Stats */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white rounded-lg p-6 shadow-md text-center">
              <div className="text-3xl font-bold text-blue-500 mb-2">
                {lessons.filter(l => !l.is_pro_only).length}
              </div>
              <div className="text-gray-600">Bepul darslar</div>
            </div>
            
            <div className="bg-white rounded-lg p-6 shadow-md text-center">
              <div className="text-3xl font-bold text-purple-500 mb-2">
                {lessons.filter(l => l.is_pro_only).length}
              </div>
              <div className="text-gray-600">PRO darslar</div>
            </div>
            
            <div className="bg-white rounded-lg p-6 shadow-md text-center">
              <div className="text-3xl font-bold text-green-500 mb-2">
                {user?.plan_type === 'pro' ? lessons.length : lessons.filter(l => !l.is_pro_only).length}
              </div>
              <div className="text-gray-600">Sizga ochiq</div>
            </div>
          </div>
          
          {/* Lessons */}
          <div className="bg-white rounded-lg p-6 shadow-md">
            <h2 className="text-2xl font-bold mb-6">📚 Darslar</h2>
            <div className="grid md:grid-cols-2 gap-4">
              {lessons.map((lesson, index) => (
                <div 
                  key={lesson.id}
                  className={`p-4 rounded-lg border-2 ${
                    lesson.is_pro_only && user?.plan_type !== 'pro'
                      ? 'border-gray-200 bg-gray-50'
                      : 'border-purple-200 bg-purple-50 hover:bg-purple-100'
                  } transition-colors cursor-pointer`}
                >
                  <div className="flex justify-between items-start mb-2">
                    <h3 className="font-semibold text-gray-800">{lesson.title}</h3>
                    {lesson.is_pro_only && (
                      <span className="text-purple-500 text-sm">🔒 PRO</span>
                    )}
                  </div>
                  <p className="text-sm text-gray-600 mb-2">Kategoriya: {lesson.category}</p>
                  {lesson.is_pro_only && user?.plan_type !== 'pro' && (
                    <p className="text-xs text-gray-500">PRO obuna kerak</p>
                  )}
                </div>
              ))}
            </div>
          </div>
          
          {/* Certificate */}
          <div className="bg-gradient-to-r from-yellow-400 to-orange-500 rounded-lg p-6 shadow-md mt-8 text-center">
            <h3 className="text-2xl font-bold text-white mb-4">🏆 Sertifikat olish</h3>
            <p className="text-white mb-6">
              Darslarni tugatganingizdan so'ng rasmiy sertifikat oling
            </p>
            <button className="bg-white text-orange-500 px-6 py-3 rounded-lg font-semibold hover:bg-gray-100 transition-colors">
              Sertifikat yuklash
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard