import axios from 'axios';
import { Platform } from 'react-native';

// For Android emulator, use 10.0.2.2. For Web/iOS, use localhost.
const BASE_URL = Platform.OS === 'android' ? 'http://10.0.2.2:8000/api/v1' : 'http://localhost:8000/api/v1';

export const api = axios.create({
    baseURL: BASE_URL,
    withCredentials: true, // Crucial for sending our session cookie
    headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }
});

// Add an interceptor to handle unauthorized errors globally (like redirecting to login)
api.interceptors.response.use(
    (response) => response,
    (error) => {
        if (error.response && error.response.status === 401) {
            // In a more complex setup, we could trigger a logout action here
            console.log("Unauthorized request, user might need to log in");
        }
        return Promise.reject(error);
    }
);
