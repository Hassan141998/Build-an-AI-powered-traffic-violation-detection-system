"use client";

import { useState, useEffect } from "react";

export default function Reports() {
    const [violations, setViolations] = useState([]);

    useEffect(() => {
        fetch("http://localhost:8000/violations/?limit=50")
            .then(res => res.json())
            .then(data => setViolations(data));
    }, []);

    return (
        <div className="min-h-screen bg-gray-900 text-white p-8">
            <h1 className="text-3xl font-bold mb-6">Violation Reports</h1>

            <div className="overflow-x-auto bg-gray-800 rounded-xl">
                <table className="w-full text-left">
                    <thead className="bg-gray-700 text-gray-300">
                        <tr>
                            <th className="p-4">ID</th>
                            <th className="p-4">Type</th>
                            <th className="p-4">Plate</th>
                            <th className="p-4">Time</th>
                            <th className="p-4">Status</th>
                            <th className="p-4">Evidence</th>
                        </tr>
                    </thead>
                    <tbody>
                        {violations.map((v: any) => (
                            <tr key={v.id} className="border-b border-gray-700 hover:bg-gray-750">
                                <td className="p-4">{v.id}</td>
                                <td className="p-4 font-bold text-red-400">{v.violation_type}</td>
                                <td className="p-4 font-mono">{v.plate_number}</td>
                                <td className="p-4">{new Date(v.timestamp).toLocaleString()}</td>
                                <td className="p-4">{v.status}</td>
                                <td className="p-4">
                                    <a href={`http://localhost:8000/${v.image_path}`} target="_blank" className="text-blue-400 underline">View</a>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
