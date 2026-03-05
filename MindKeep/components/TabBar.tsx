import React from 'react';
import { View, TouchableOpacity, StyleSheet, Dimensions } from 'react-native';
import { BottomTabBarProps } from '@react-navigation/bottom-tabs';
import { COLORS, SIZES } from '../constants/theme';

export function TabBar({ state, descriptors, navigation }: BottomTabBarProps) {
    return (
        <View style={styles.container}>
            <View style={styles.content}>
                {state.routes.map((route, index) => {
                    const { options } = descriptors[route.key];
                    const isFocused = state.index === index;

                    const onPress = () => {
                        const event = navigation.emit({
                            type: 'tabPress',
                            target: route.key,
                            canPreventDefault: true,
                        });

                        if (!isFocused && !event.defaultPrevented) {
                            navigation.navigate(route.name, route.params);
                        }
                    };

                    return (
                        <TouchableOpacity
                            key={route.key}
                            onPress={onPress}
                            style={[styles.tabItem, isFocused && styles.tabItemFocused]}
                        >
                            {options.tabBarIcon && options.tabBarIcon({ focused: isFocused, color: isFocused ? COLORS.primary : COLORS.textMuted, size: 24 })}
                        </TouchableOpacity>
                    );
                })}
            </View>
        </View>
    );
}

const styles = StyleSheet.create({
    container: {
        position: 'absolute',
        bottom: 30,
        left: 0,
        right: 0,
        alignItems: 'center',
        justifyContent: 'center',
        backgroundColor: 'transparent',
    },
    content: {
        flexDirection: 'row',
        backgroundColor: COLORS.surfaceWhite,
        borderRadius: SIZES.radius.pill,
        paddingHorizontal: SIZES.padding.md,
        paddingVertical: SIZES.padding.sm,
        shadowColor: '#000',
        shadowOffset: { width: 0, height: 4 },
        shadowOpacity: 0.1,
        shadowRadius: 12,
        elevation: 5,
        borderWidth: 1,
        borderColor: COLORS.border,
    },
    tabItem: {
        padding: SIZES.padding.sm,
        marginHorizontal: 4,
        borderRadius: SIZES.radius.pill,
    },
    tabItemFocused: {
        backgroundColor: COLORS.bgMain, // A light highlight behind the active icon
    }
});
