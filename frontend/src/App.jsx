import React, { useRef, useState, useCallback } from 'react';
import Webcam from 'react-webcam';
import axios from 'axios';
import { Camera, Loader2, RefreshCcw } from 'lucide-react';

const API_URL = 'http://localhost:8000';

function App() {
  const webcamRef = useRef(null);
  const [imgSrc, setImgSrc] = useState(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);
  const [camError, setCamError] = useState(false);

  const analyzeFace = async (base64Image) => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.post(`${API_URL}/analyze-face`, {
        image: base64Image
      });
      setResults(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || "An error occurred during analysis.");
    } finally {
      setLoading(false);
    }
  };

  const capture = useCallback(() => {
    if (camError) {
      setError("Camera access is denied or unavailable.");
      return;
    }
    const imageSrc = webcamRef.current?.getScreenshot();
    if (!imageSrc) {
      setError("Failed to capture image. Please ensure your camera is working.");
      return;
    }
    setImgSrc(imageSrc);
    analyzeFace(imageSrc);
  }, [webcamRef, camError]);

  const reset = () => {
    setImgSrc(null);
    setResults(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gray-100 py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-extrabold text-gray-900 tracking-tight">
            FrameMatch AI Live
          </h1>
          <p className="mt-4 text-lg text-gray-500">
            Real-time face shape detection & glasses recommendation
          </p>
        </div>

        <div className="bg-white rounded-2xl shadow-xl overflow-hidden mb-8">
          <div className="p-6 sm:p-10">
            {!imgSrc ? (
              <div className="flex flex-col items-center">
                <div className="relative rounded-xl overflow-hidden shadow-lg border-4 border-gray-200">
                  <Webcam
                    audio={false}
                    ref={webcamRef}
                    screenshotFormat="image/jpeg"
                    videoConstraints={{ facingMode: "user" }}
                    onUserMediaError={() => setCamError(true)}
                    className="w-full max-w-2xl"
                  />
                  {/* Overlay guides */}
                  <div className="absolute inset-0 border-2 border-dashed border-white/50 m-12 rounded-[100%] pointer-events-none" />
                </div>
                <button
                  onClick={capture}
                  disabled={loading}
                  className={`mt-8 flex items-center gap-2 text-white px-8 py-4 rounded-full font-semibold text-lg transition-all shadow-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 ${loading ? 'bg-indigo-400 cursor-not-allowed' : 'bg-indigo-600 hover:bg-indigo-700'}`}
                >
                  <Camera size={24} />
                  Capture & Analyze
                </button>
              </div>
            ) : (
              <div className="flex flex-col items-center">
                <img src={imgSrc} alt="Captured" className="rounded-xl shadow-lg border-4 border-gray-200 w-full max-w-md mb-6" />
                
                {loading && (
                  <div className="flex items-center gap-3 text-indigo-600 font-medium my-4 text-lg">
                    <Loader2 className="animate-spin" size={28} />
                    Analyzing face landmarks...
                  </div>
                )}

                {error && (
                  <div className="bg-red-50 text-red-700 px-6 py-4 rounded-lg w-full max-w-md text-center font-medium border border-red-200 mb-6">
                    {error}
                  </div>
                )}

                {!loading && <button
                  onClick={reset}
                  className="flex items-center gap-2 bg-gray-200 hover:bg-gray-300 text-gray-800 px-6 py-3 rounded-full font-medium transition-all shadow-sm"
                >
                  <RefreshCcw size={20} />
                  Try Again
                </button>}
              </div>
            )}
          </div>
        </div>

        {/* Results Section */}
        {results && !loading && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden border-t-8 border-indigo-500">
            <div className="p-6 sm:p-10">
              <div className="text-center mb-10">
                <h2 className="text-2xl font-bold text-gray-900 mb-2">Analysis Complete!</h2>
                <div className="inline-flex items-center justify-center px-4 py-2 bg-indigo-100 text-indigo-800 rounded-full text-lg font-semibold">
                  Detected Face Shape: {results.face_shape}
                </div>
              </div>

              <div>
                <h3 className="text-xl font-bold text-gray-800 mb-6 border-b pb-2">Recommended Styles</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
                  {results.recommendations.map((item, idx) => (
                    <div key={idx} className="bg-white border rounded-xl overflow-hidden shadow-sm hover:shadow-md transition-shadow group">
                      <div className="aspect-[4/3] bg-gray-100 flex items-center justify-center overflow-hidden">
                        <img 
                          src={`${API_URL}${item.image}`} 
                          alt={item.name}
                          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                          onError={(e) => {
                            if (!e.target.dataset.failed) {
                              e.target.dataset.failed = "true";
                              e.target.src = 'https://placehold.co/400x300/E2E8F0/1E293B?text=' + item.name;
                            }
                          }}
                        />
                      </div>
                      <div className="p-5">
                        <h4 className="font-bold text-gray-900 text-lg mb-1">{item.name}</h4>
                        <span className="inline-block px-2.5 py-1 bg-gray-100 text-gray-600 rounded-md text-xs font-medium uppercase tracking-wider">
                          {item.tag}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
