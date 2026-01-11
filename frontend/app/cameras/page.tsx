"use client";

import { useState, useEffect } from "react";

export default function CameraManagement() {
    const [cameras, setCameras] = useState([]);
    const [name, setName] = useState("");
    const [source, setSource] = useState("");
    const [location, setLocation] = useState("");

    useEffect(() => {
        fetch("http://localhost:8000/cameras/")
            .then(res => res.json())
            .then(data => setCameras(data));
    }, []);

    const addCamera = async (e) => {
        e.preventDefault();
        const res = await fetch("http://localhost:8000/cameras/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, source, location, is_active: true }),
        });
        if (res.ok) {
            const newCam = await res.json();
            setCameras([...cameras, newCam]);
            setName(""); setSource(""); setLocation("");
        }
    };

    return (
        <div className="min-h-screen bg-gray-900 text-white p-8">
            <h1 className="text-3xl font-bold mb-6">Camera Management</h1>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                <div className="bg-gray-800 p-6 rounded-xl">
                    <h2 className="text-xl font-semibold mb-4">Add New Camera</h2>
                    <form onSubmit={addCamera} className="space-y-4">
                        <div>
                            <label className="block text-sm text-gray-400">Camera Name</label>
                            <input value={name} onChange={e => setName(e.target.value)} className="w-full bg-gray-700 p-2 rounded text-white" required />
                        </div>
                        <div>
                            <label className="block text-sm text-gray-400">Source (RTSP/USB)</label>
                            <input value={source} onChange={e => setSource(e.target.value)} className="w-full bg-gray-700 p-2 rounded text-white" placeholder="rtsp://... or 0" required />
                        </div>
                        <div>
                            <label className="block text-sm text-gray-400">Location</label>
                            <input value={location} onChange={e => setLocation(e.target.value)} className="w-full bg-gray-700 p-2 rounded text-white" required />
                        </div>
                        <button type="submit" className="w-full bg-blue-600 hover:bg-blue-500 p-2 rounded font-bold">Add Camera</button>
                    </form>
                </div>

                <div className="bg-gray-800 p-6 rounded-xl">
                    <h2 className="text-xl font-semibold mb-4">Active Cameras</h2>
                    <ul className="space-y-2">
                        {cameras.map((cam: any) => (
                            <li key={cam.id} className="bg-gray-700 p-3 rounded flex justify-between items-center">
                                <div>
                                    <div className="font-bold">{cam.name}</div>
                                    <div className="text-xs text-gray-400">{cam.source}</div>
                                </div>
                                <span className="bg-green-600 text-xs px-2 py-1 rounded">Active</span>
                            </li>
                        ))}
                    </ul>
                </div>
            </div>
        </div>
    );
}
