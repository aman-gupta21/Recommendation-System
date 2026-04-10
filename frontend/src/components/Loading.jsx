import React from 'react';
import { FaSpinner } from 'react-icons/fa';

const Loading = ({ message = 'Loading...' }) => {
  return (
    <div className="flex justify-center items-center min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="text-center">
        <div className="mb-6 flex justify-center">
          <FaSpinner className="text-5xl text-blue-600 animate-spin" />
        </div>
        <h2 className="text-2xl font-bold text-gray-800 mb-2">E-Commerce AI</h2>
        <p className="text-gray-600 text-lg">{message}</p>
        <div className="mt-6 flex justify-center gap-1">
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce" style={{ animationDelay: '0s' }}></div>
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce" style={{ animationDelay: '0.15s' }}></div>
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce" style={{ animationDelay: '0.3s' }}></div>
        </div>
      </div>
    </div>
  );
};

export default Loading;
