"use client";

import { useEffect, useState } from "react";

interface Violation {
  id: number;
  violation_type: str;
  timestamp: string;
  image_path: string;
  plate_number: string;
  status: string;
}

interface Camera {
  id: number;
  name: string;
  location: string;
  is_active: bool;
}

export default function Home() {
  const [violations, setViolations] = useState<Violation[]>([]);
  const [cameras, setCameras] = useState<Camera[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchData = async () => {
    try {
      const vRes = await fetch("http://localhost:8000/violations/?limit=10");
      const cRes = await fetch("http://localhost:8000/cameras/");

      if (vRes.ok) setViolations(await vRes.json());
      if (cRes.ok) setCameras(await cRes.json());
    } catch (error) {
      console.error("Failed to fetch data:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000); // Poll every 5s
    return () => clearInterval(interval);
  }, []);

  return (
    <main className="min-h-screen bg-gray-900 text-white p-8">
      <header className="mb-8 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500">
            Traffic Violation AI
          </h1>
          <p className="text-gray-400">Real-time Monitoring System</p>
        </div>
        <div className="bg-gray-800 px-4 py-2 rounded-lg">
          <span className="text-green-400 font-mono">● System Online</span>
        </div>
      </header>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-lg">
          <h3 className="text-gray-400 text-sm uppercase tracking-wider">Active Cameras</h3>
          <p className="text-4xl font-bold mt-2">{cameras.length}</p>
        </div>
        <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-lg">
          <h3 className="text-gray-400 text-sm uppercase tracking-wider">Violations (Today)</h3>
          <p className="text-4xl font-bold mt-2 text-red-500">{violations.length}</p>
        </div>
        <div className="bg-gray-800 p-6 rounded-xl border border-gray-700 shadow-lg">
          <h3 className="text-gray-400 text-sm uppercase tracking-wider">System Health</h3>
          <p className="text-4xl font-bold mt-2 text-blue-500">98%</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Recent Violations */}
        <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-hidden">
          <div className="p-4 border-b border-gray-700 flex justify-between items-center">
            <h2 className="text-xl font-semibold">Recent Violations</h2>
            <button className="text-sm text-blue-400 hover:text-blue-300">View All</button>
          </div>
          <div className="p-4 space-y-4">
            {violations.length === 0 ? (
              <p className="text-gray-500 text-center py-8">No violations recorded yet.</p>
            ) : (
              violations.map((v) => (
                <div key={v.id} className="flex items-center bg-gray-750 p-3 rounded-lg hover:bg-gray-700 transition">
                  <div className="w-16 h-16 bg-gray-900 rounded-md mr-4 overflow-hidden relative">
                    {/* Placeholder for image */}
                    <img src={`http://localhost:8000/${v.image_path}`} alt="Evidence" className="object-cover w-full h-full" />
                  </div>
                  <div className="flex-1">
                    <h4 className="font-bold text-red-400">{v.violation_type}</h4>
                    <p className="text-sm text-gray-400">{v.plate_number || "Unknown Plate"}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-xs text-gray-500">{new Date(v.timestamp).toLocaleTimeString()}</p>
                    <span className="text-xs bg-yellow-900 text-yellow-200 px-2 py-1 rounded-full">{v.status}</span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Camera Status */}
        <div className="bg-gray-800 rounded-xl border border-gray-700 overflow-hidden">
          <div className="p-4 border-b border-gray-700">
            <h2 className="text-xl font-semibold">Live Feeds</h2>
          </div>
          <div className="p-4 grid grid-cols-2 gap-4">
            {cameras.length === 0 ? (
              <div className="col-span-2 text-center text-gray-500 py-8">No cameras connected.</div>
            ) : (
              cameras.map(cam => (
                <div key={cam.id} className="relative aspect-video bg-black rounded-lg overflow-hidden border border-gray-600">
                  <div className="absolute top-2 left-2 bg-red-600 text-white text-xs px-2 py-0.5 rounded animate-pulse">LIVE</div>
                  <div className="absolute bottom-2 left-2 text-white text-sm font-medium drop-shadow-md">{cam.name}</div>
                  {/* Placeholder or Cam Stream */}
                  <div className="w-full h-full flex items-center justify-center text-gray-600">
                    CA M {cam.id}
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </main>
  );
}
