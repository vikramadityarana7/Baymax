import React, { useEffect, useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import API from '../Api';

const AppointmentForm = () => {
  const [doctors, setDoctors] = useState([]);
  const [selectedDoctor, setSelectedDoctor] = useState('');
  const [dateTime, setDateTime] = useState('');
  const [symptoms, setSymptoms] = useState('');
  const [patient, setPatient] = useState('');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState('');
  
  const location = useLocation();
  const navigate = useNavigate();

  useEffect(() => {
    const fetchDoctors = async () => {
      try {
        const response = await API.get('users/doctors/');
        console.log('Doctors fetched:', response.data);
        setDoctors(response.data);
        
        // Check if a doctor was pre-selected from the doctor list
        if (location.state?.selectedDoctor) {
          const preSelectedDoctor = location.state.selectedDoctor;
          setSelectedDoctor(preSelectedDoctor.username);
        }
      } catch (error) {
        console.error('Error fetching doctors:', error);
        setError('Failed to load doctors. Please try again.');
      }
    };

    // Check if user is logged in and auto-populate patient name
    const currentUser = localStorage.getItem('currentUser');
    if (currentUser) {
      const userData = JSON.parse(currentUser);
      setPatient(userData.username);
    }

    fetchDoctors();
  }, [location.state]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    
    const [date, time] = dateTime.split('T');

    try {
      await API.post('appointments/', {
        doctor: selectedDoctor,
        patient_name: patient,
        date: date,
        time: time,
        symptoms: symptoms,
        status: "Pending"
      });
      
      setSuccess(true);
      setTimeout(() => {
        navigate('/my-appointments');
      }, 2000);
      
    } catch (error) {
      console.error(error);
      setError('Error booking appointment. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const getSelectedDoctorInfo = () => {
    return doctors.find(doc => doc.username === selectedDoctor);
  };

  if (success) {
    return (
      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="bg-green-50 dark:bg-green-900/20 border border-green-200 dark:border-green-800 rounded-lg p-8 text-center">
          <div className="w-16 h-16 bg-green-100 dark:bg-green-900/30 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg className="w-8 h-8 text-green-600 dark:text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7"></path>
            </svg>
          </div>
          <h2 className="text-2xl font-bold text-green-800 dark:text-green-200 mb-2">
            Appointment Booked Successfully!
          </h2>
          <p className="text-green-600 dark:text-green-300 mb-2">
            Your appointment has been scheduled with <strong>Pending</strong> status.
          </p>
          <p className="text-green-600 dark:text-green-300 mb-4">
            You will be redirected to view your appointment status and details.
          </p>
          <div className="bg-green-100 dark:bg-green-900/30 rounded-lg p-4 mb-4">
            <p className="text-green-800 dark:text-green-200 text-sm">
              <strong>Next Steps:</strong> Your appointment is pending doctor confirmation. 
              You'll be able to track the status and receive updates on your appointments page.
            </p>
          </div>
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-green-600 mx-auto"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      {/* Header */}
      <div className="text-center mb-8">
        <div className="inline-flex items-center justify-center w-16 h-16 bg-blue-100 dark:bg-blue-900/30 rounded-full mb-4">
          <svg className="w-8 h-8 text-blue-600 dark:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M8 7V3a2 2 0 012-2h4a2 2 0 012 2v4m-6 0V6a2 2 0 012-2h4a2 2 0 012 2v1m-6 0h8m-8 0H6a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V9a2 2 0 00-2-2h-2"></path>
          </svg>
        </div>
        <h1 className="text-3xl font-bold text-gray-900 dark:text-gray-50 mb-2">
          Book an Appointment
        </h1>
        <p className="text-gray-600 dark:text-gray-400">
          Schedule your visit with our healthcare professionals
        </p>
      </div>

      {/* Form */}
      <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-lg border border-gray-200 dark:border-gray-700 p-8">
        {error && (
          <div className="mb-6 bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-4">
            <div className="flex items-center">
              <svg className="w-5 h-5 text-red-500 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              <p className="text-red-700 dark:text-red-300">{error}</p>
            </div>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Patient Name */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Patient Name *
            </label>
            <input
              type="text"
              value={patient}
              onChange={(e) => setPatient(e.target.value)}
              required
              readOnly={localStorage.getItem('currentUser')}
              className={`w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-700 dark:text-gray-100 transition-colors ${
                localStorage.getItem('currentUser') ? 'bg-gray-100 dark:bg-gray-600 cursor-not-allowed' : ''
              }`}
              placeholder="Enter your full name"
            />
            {localStorage.getItem('currentUser') && (
              <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                Using logged-in account information
              </p>
            )}
          </div>

          {/* Doctor Selection */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Select Doctor *
            </label>
            <select 
              value={selectedDoctor} 
              onChange={(e) => setSelectedDoctor(e.target.value)} 
              required
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-700 dark:text-gray-100 transition-colors"
            >
              <option value="">Choose a doctor</option>
              {doctors.map((doc, idx) => (
                <option key={idx} value={doc.username}>
                  Dr. {doc.username} - {doc.specialization}
                </option>
              ))}
            </select>
            
            {/* Selected Doctor Info */}
            {selectedDoctor && getSelectedDoctorInfo() && (
              <div className="mt-3 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-200 dark:border-blue-800">
                <div className="flex items-center">
                  <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center text-white font-semibold mr-3">
                    {getSelectedDoctorInfo().username.charAt(0).toUpperCase()}
                  </div>
                  <div>
                    <p className="font-medium text-gray-900 dark:text-gray-100">
                      Dr. {getSelectedDoctorInfo().username}
                    </p>
                    <p className="text-sm text-gray-600 dark:text-gray-400">
                      {getSelectedDoctorInfo().specialization}
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Date and Time */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Appointment Date & Time *
            </label>
            <input
              type="datetime-local"
              value={dateTime}
              onChange={(e) => setDateTime(e.target.value)}
              required
              min={new Date().toISOString().slice(0, 16)}
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-700 dark:text-gray-100 transition-colors"
            />
          </div>

          {/* Symptoms */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Symptoms & Reason for Visit *
            </label>
            <textarea
              placeholder="Please describe your symptoms or reason for the appointment..."
              value={symptoms}
              onChange={(e) => setSymptoms(e.target.value)}
              rows={4}
              required
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-700 dark:text-gray-100 transition-colors resize-none"
            />
          </div>

          {/* Submit Button */}
          <div className="flex space-x-4">
            <button
              type="button"
              onClick={() => navigate(-1)}
              className="flex-1 px-6 py-3 border border-gray-300 dark:border-gray-600 text-gray-700 dark:text-gray-300 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors font-medium"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex-1 px-6 py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-blue-400 text-white rounded-lg transition-colors font-medium flex items-center justify-center"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                  Booking...
                </>
              ) : (
                'Book Appointment'
              )}
            </button>
          </div>
        </form>
      </div>

      {/* Help Section */}
      <div className="mt-8 text-center">
        <p className="text-gray-600 dark:text-gray-400">
          Need help? 
          <button className="ml-2 text-blue-600 dark:text-blue-400 hover:underline font-medium">
            Contact Support
          </button>
        </p>
      </div>
    </div>
  );
};

export default AppointmentForm;
