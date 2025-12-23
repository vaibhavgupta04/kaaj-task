import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getApplications } from '../api';

const Dashboard: React.FC = () => {
    const [applications, setApplications] = useState<any[]>([]);

    useEffect(() => {
        getApplications().then(setApplications).catch(console.error);
    }, []);

    return (
        <div className="bg-white shadow overflow-hidden sm:rounded-md">
            <div className="px-4 py-5 border-b border-gray-200 sm:px-6 flex justify-between items-center">
                <h3 className="text-lg leading-6 font-medium text-gray-900">Recent Applications</h3>
                <Link to="/apply" className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700">
                    New Application
                </Link>
            </div>
            <ul className="divide-y divide-gray-200">
                {applications.length === 0 && <li className="px-4 py-4 text-gray-500">No applications yet.</li>}
                {applications.map((app) => (
                    <li key={app.id}>
                        <Link to={`/applications/${app.id}`} className="block hover:bg-gray-50">
                            <div className="px-4 py-4 sm:px-6">
                                <div className="flex items-center justify-between">
                                    <p className="text-sm font-medium text-indigo-600 truncate">{app.business_name}</p>
                                    <div className="ml-2 flex-shrink-0 flex">
                                        <p className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${app.status === 'processed' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}`}>
                                            {app.status}
                                        </p>
                                    </div>
                                </div>
                                <div className="mt-2 sm:flex sm:justify-between">
                                    <div className="sm:flex">
                                        <p className="flex items-center text-sm text-gray-500">
                                            Amount: ${app.amount_requested}
                                        </p>
                                        <p className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0 sm:ml-6">
                                            Matches: {app.match_results ? app.match_results.filter((m: any) => m.status === 'eligible').length : 0}
                                        </p>
                                    </div>
                                    <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0">
                                        <p>
                                            Created on <time dateTime={app.created_at}>{new Date(app.created_at).toLocaleDateString()}</time>
                                        </p>
                                    </div>
                                </div>
                            </div>
                        </Link>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Dashboard;
