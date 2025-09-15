import React from 'react'
import { Link } from 'react-router-dom'

function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-r from-blue-500 to-purple-600 text-white">
      <div className="container mx-auto px-6 py-16">
        <div className="text-center">
          <h1 className="text-5xl font-bold mb-8">
            🇺🇿 Uzbek AI Guide
          </h1>
          <p className="text-xl mb-12">
            O'zingizni O'zbek tilida dasturlash va AI ga o'rgating!
          </p>
          
          <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
            <div className="bg-white/10 backdrop-blur-sm rounded-lg p-8">
              <h2 className="text-2xl font-bold mb-4">🆓 Bepul versiya</h2>
              <ul className="text-left space-y-2 mb-6">
                <li>✅ 3 AI so'rov/kun</li>
                <li>✅ 5 ta dars</li>
                <li>✅ 1 test/kun</li>
                <li>✅ Asosiy sertifikat</li>
              </ul>
              <a 
                href="https://t.me/UzbekAIGuideBot" 
                target="_blank"
                className="bg-green-500 text-white px-6 py-3 rounded-lg font-semibold hover:bg-green-600 transition-colors inline-block"
              >
                Bepul boshlash
              </a>
            </div>
            
            <div className="bg-gradient-to-r from-yellow-400 to-orange-500 rounded-lg p-8 text-gray-900">
              <h2 className="text-2xl font-bold mb-4">⭐ PRO obuna</h2>
              <ul className="text-left space-y-2 mb-6">
                <li>✅ Cheksiz AI so'rovlar</li>
                <li>✅ 50+ premium dars</li>
                <li>✅ Cheksiz testlar</li>
                <li>✅ Rasmiy sertifikatlar</li>
                <li>✅ Premium qo'llab-quvvatlash</li>
              </ul>
              <Link 
                to="/upgrade"
                className="bg-purple-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-purple-700 transition-colors inline-block"
              >
                PRO obuna - 5,000 so'm/oy
              </Link>
            </div>
          </div>
          
          <div className="mt-16">
            <h3 className="text-3xl font-bold mb-8">Nima o'rganasiz?</h3>
            <div className="grid md:grid-cols-3 gap-6 text-center">
              <div className="bg-white/10 rounded-lg p-6">
                <div className="text-4xl mb-4">🐍</div>
                <h4 className="text-xl font-bold mb-2">Python dasturlash</h4>
                <p>Zamonaviy dasturlash tilini o'zbek tilida o'rganing</p>
              </div>
              <div className="bg-white/10 rounded-lg p-6">
                <div className="text-4xl mb-4">🤖</div>
                <h4 className="text-xl font-bold mb-2">Artificial Intelligence</h4>
                <p>AI va Machine Learning asoslarini o'zlashtiring</p>
              </div>
              <div className="bg-white/10 rounded-lg p-6">
                <div className="text-4xl mb-4">💻</div>
                <h4 className="text-xl font-bold mb-2">Web Development</h4>
                <p>Zamonaviy web saytlar yaratishni o'rganing</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Home