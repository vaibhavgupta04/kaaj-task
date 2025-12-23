import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getApplication, getLenders } from '../api';

const ApplicationDetail: React.FC = () => {
    const { id } = useParams<{ id: string }>();
    const [application, setApplication] = useState<any>(null);
    const [lenders, setLenders] = useState<any[]>([]);

    useEffect(() => {
        if (id) {
            getApplication(parseInt(id)).then(setApplication).catch(console.error);
            getLenders().then(setLenders).catch(console.error);
        }
    }, [id]);

    if (!application) return <div className="p-4">Loading...</div>;

    // Enrich match results with Lender/Policy Names (since backend might return IDs)
    // Logic: The match object has lender_id, policy_id. We can find names from lenders list if needed
    // Or better, backend should return names.
    // My backend schema match_results has `lender` relationship but it wasn't eager loaded nested deep?
    // Let's rely on IDs or names if available.
    // Actually, I put `lender = relationship` in MatchResult model. 
    // And `router.get` uses `selectinload(LoanApplication.match_results)`. 
    // It might not load the `lender` inside `match_results` unless I chain it.
    // In `applications.py`: `options(selectinload(LoanApplication.match_results)`
    // If I want nested, I need `selectinload(LoanApplication.match_results).selectinload(MatchResult.lender)`.
    // I didn't do that. So I might only have IDs.
    // I'll map them manually here using `lenders` state for simplicity.

    const getLenderName = (lenderId: number) => {
        const l = lenders.find(x => x.id === lenderId);
        return l ? l.name : `Lender #${lenderId}`;
    };

    const getPolicyName = (lenderId: number, policyId: number) => {
        const l = lenders.find(x => x.id === lenderId);
        if (!l) return `Policy #${policyId}`;
        const p = l.policies.find((x: any) => x.id === policyId);
        return p ? p.name : `Policy #${policyId}`;
    };

    return (
        <div className="space-y-6">
            <div className="bg-white px-4 py-5 shadow sm:rounded-lg sm:p-6">
                <h2 className="text-2xl font-bold text-gray-900 mb-4">{application.business_name}</h2>
                <div className="grid grid-cols-2 gap-4 text-sm text-gray-500">
                    <div>
                        <p>Status: <span className="font-semibold">{application.status}</span></p>
                        <p>Amount Requested: ${application.amount_requested}</p>
                        <p>Years in Business: {application.years_in_business}</p>
                    </div>
                    <div>
                        <p>Credit Score: {application.credit_score}</p>
                        <p>Annual Revenue: ${application.annual_revenue}</p>
                        <p>Industry: {application.industry_code || 'N/A'}</p>
                    </div>
                </div>
            </div>

            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
                <div className="px-4 py-5 sm:px-6">
                    <h3 className="text-lg leading-6 font-medium text-gray-900">Matching Results</h3>
                </div>
                <ul className="divide-y divide-gray-200">
                    {application.match_results && application.match_results.map((match: any) => (
                        <li key={match.id} className={`px-4 py-4 sm:px-6 ${match.status === 'eligible' ? 'bg-green-50' : 'bg-red-50'}`}>
                            <div className="flex items-center justify-between">
                                <div>
                                    <h4 className="text-md font-bold text-gray-900">
                                        {getLenderName(match.lender_id)} - {getPolicyName(match.lender_id, match.policy_id)}
                                    </h4>
                                    <p className={`text-sm font-semibold ${match.status === 'eligible' ? 'text-green-700' : 'text-red-700'}`}>
                                        {match.status.toUpperCase()} (Fit Score: {match.fit_score})
                                    </p>
                                </div>
                            </div>
                            {match.rejection_reasons && match.rejection_reasons.length > 0 && (
                                <div className="mt-2">
                                    <p className="text-sm font-medium text-gray-700">Reasons:</p>
                                    <ul className="list-disc pl-5 text-sm text-gray-600">
                                        {match.rejection_reasons.map((r: string, idx: number) => (
                                            <li key={idx}>{r}</li>
                                        ))}
                                    </ul>
                                </div>
                            )}
                        </li>
                    ))}
                    {(!application.match_results || application.match_results.length === 0) && (
                        <li className="px-4 py-4 text-gray-500">No matches found (or not run yet).</li>
                    )}
                </ul>
            </div>
        </div>
    );
};

export default ApplicationDetail;
