import { create } from 'zustand';

interface User {
    id: number;
    email: string;
    full_name?: string;
}

interface AppState {
    user: User | null;
    isAuthenticated: boolean;
    setUser: (user: User | null) => void;
    logout: () => void;

    // Later we can add items, habits, or locations here
    // items: any[];
    // setItems: (items: any[]) => void;
}

export const useAppStore = create<AppState>((set) => ({
    user: null,
    isAuthenticated: false,
    setUser: (user) => set({ user, isAuthenticated: !!user }),
    logout: () => set({ user: null, isAuthenticated: false }),
}));
