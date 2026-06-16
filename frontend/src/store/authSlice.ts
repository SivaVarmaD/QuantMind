import {
    createSlice,
    type PayloadAction,
} from "@reduxjs/toolkit";

import type {
    RootState,
} from "./index";


export interface User {
    id: string;

    name: string;

    email: string;

    role: string;
}


interface AuthState {
    isAuthenticated: boolean;

    accessToken:
        string | null;

    user:
        User | null;
}


const loadState =
    (): AuthState => {

        try {

            const serialized =
                localStorage.getItem(
                    "quantmind-auth",
                );

            if (
                serialized ===
                null
            ) {

                return {
                    isAuthenticated:
                        false,

                    accessToken:
                        null,

                    user:
                        null,
                };
            }

            return JSON.parse(
                serialized,
            ) as AuthState;

        } catch {

            return {
                isAuthenticated:
                    false,

                accessToken:
                    null,

                user:
                    null,
            };
        }
    };


const initialState:
    AuthState =
        loadState();


const persistState =
    (
        state: AuthState,
    ): void => {

        try {

            localStorage.setItem(
                "quantmind-auth",
                JSON.stringify(
                    state,
                ),
            );

        } catch {

            /*
             * Ignore storage
             * failures.
             */
        }
    };


const authSlice =
    createSlice({
        name: "auth",

        initialState,

        reducers: {

            login(
                state,
                action:
                    PayloadAction<{
                        accessToken: string;

                        user: User;
                    }>,
            ) {

                state
                    .isAuthenticated =
                    true;

                state.accessToken =
                    action.payload
                        .accessToken;

                state.user =
                    action.payload
                        .user;

                persistState(
                    state,
                );
            },

            logout(
                state,
            ) {

                state
                    .isAuthenticated =
                    false;

                state.accessToken =
                    null;

                state.user =
                    null;

                persistState(
                    state,
                );
            },

            updateUser(
                state,
                action:
                    PayloadAction<User>,
            ) {

                state.user =
                    action.payload;

                persistState(
                    state,
                );
            },

        },
    });


export const {
    login,
    logout,
    updateUser,
} = authSlice.actions;


export const
    selectAuth =
    (
        state: RootState,
    ) => state.auth;


export const
    selectCurrentUser =
    (
        state: RootState,
    ) =>
        state.auth.user;


export const
    selectIsAuthenticated =
    (
        state: RootState,
    ) =>
        state.auth
            .isAuthenticated;


export const
    selectAccessToken =
    (
        state: RootState,
    ) =>
        state.auth
            .accessToken;


export default
    authSlice.reducer;
