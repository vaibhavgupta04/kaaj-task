import React, { useEffect, useState } from 'react';
import { useForm } from 'react-hook-form';
import { getLenders, createLender, createPolicy } from '../api';

const PolicyManager: React.FC = () => {
    const [lenders, setLenders] = useState<any[]>([]);
    const { register: registerLender, handleSubmit: handleLenderSubmit, reset: resetLender } = useForm();

    const refresh = () => getLenders().then(setLenders).catch(console.error);

    useEffect(() => {
        refresh();
    }, []);

    const onLenderSubmit = async (data: any) => {
        await createLender(data);
        resetLender();
        refresh();
    };

    return (
        <div className="space-y-6">
            <div className="bg-white px-4 py-5 shadow sm:rounded-lg sm:p-6">
                <h3 className="text-lg leading-6 font-medium text-gray-900">Add New Lender</h3>
                <form onSubmit={handleLenderSubmit(onLenderSubmit)} className="mt-5 sm:flex sm:items-center">
                    <div className="w-full sm:max-w-xs">
                        <input {...registerLender("name", { required: true })} className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-gray-300 rounded-md p-2 border" placeholder="Lender Name" />
                    </div>
                    <button type="submit" className="mt-3 w-full inline-flex items-center justify-center px-4 py-2 border border-transparent shadow-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm">
                        Add Lender
                    </button>
                </form>
            </div>

            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
                <div className="px-4 py-5 sm:px-6">
                    <h3 className="text-lg leading-6 font-medium text-gray-900">Lenders & Policies</h3>
                </div>
                <ul className="divide-y divide-gray-200">
                    {lenders.map(lender => (
                        <li key={lender.id} className="px-4 py-4 sm:px-6">
                            <h4 className="text-md font-bold text-gray-900">{lender.name}</h4>
                            <p className="text-sm text-gray-500 mb-2">{lender.description}</p>

                            <div className="bg-gray-50 p-3 rounded">
                                <h5 className="text-sm font-medium text-gray-700">Policies:</h5>
                                <ul className="list-disc pl-5 text-sm text-gray-600">
                                    {lender.policies.map((p: any) => (
                                        <li key={p.id}>
                                            <strong>{p.name}</strong>:
                                            Min Credit: {p.min_credit_score || 'N/A'},
                                            Max Amount: {p.max_amount || 'N/A'}
                                        </li>
                                    ))}
                                    {lender.policies.length === 0 && <li>No policies defined.</li>}
                                </ul>
                                <PolicyForm lenderId={lender.id} onRefresh={refresh} />
                            </div>
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

const PolicyForm: React.FC<{ lenderId: number, onRefresh: () => void }> = ({ lenderId, onRefresh }) => {
    const { register, handleSubmit, reset } = useForm();

    const onSubmit = async (data: any) => {
        // clean empty
        if (!data.min_credit_score) delete data.min_credit_score;
        if (!data.max_amount) delete data.max_amount;

        await createPolicy(lenderId, data);
        reset();
        onRefresh();
    };

    return (
        <form onSubmit={handleSubmit(onSubmit)} className="mt-2 flex gap-2 items-end">
            <input {...register("name", { required: true })} placeholder="Policy Name" className="text-xs p-1 border rounded" />
            <input type="number" {...register("min_credit_score")} placeholder="Min Credit" className="text-xs p-1 border rounded w-20" />
            <input type="number" {...register("max_amount")} placeholder="Max Amt" className="text-xs p-1 border rounded w-20" />

            <button type="submit" className="text-xs bg-gray-200 hover:bg-gray-300 px-2 py-1 rounded">Add Policy</button>
        </form>
    )
}

export default PolicyManager;
