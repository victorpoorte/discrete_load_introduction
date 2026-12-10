import math
import builtins

import numpy as np

from src.models.cylinder.coupled.symbols import CoordinateSymbols, DimensionsSymbols, LoadingSymbols, LaminateSymbols, SolutionSymbols

def f_x(x, kwargs):

	# Unpack kwargs
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	thickness = kwargs.get(DimensionsSymbols.thickness)
	radius = kwargs.get(DimensionsSymbols.radius)
	length = kwargs.get(DimensionsSymbols.length)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	zeta = kwargs.get(LaminateSymbols.zeta)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	beta = kwargs.get(LaminateSymbols.beta)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)

	x0 = lambda1**4*zeta
	x1 = trig_term**2
	x2 = gamma*x1*zeta
	x3 = lambda1**2
	x4 = 1/(beta*x1*x3*zeta - x0 - x2)
	x5 = Phi0*length
	x6 = np.exp(x5)
	x7 = np.exp(lambda0*length)
	x8 = 1/thickness
	x9 = discrete_load*x8*np.sin((1/2)*load_introduction_angle*trig_term)*(builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))/(radius*trig_term)
	x10 = x9/np.pi - 2*x9/(load_introduction_angle*number_of_loading_points)
	x11 = x5*x6 + x6
	x12 = Phi0*x10
	x13 = x11*x12
	x14 = lambda0*x7
	x15 = np.pi*x1
	x16 = Phi0*x15
	x17 = lambda0**4*zeta
	x18 = thickness*x2
	x19 = lambda0**2
	x20 = 1/(beta*thickness*x1*x19*zeta - thickness*x17 - x18)
	x21 = np.exp(lambda1*length)
	x22 = lambda1*x21
	x23 = x15*x8
	x24 = 1/(beta*thickness*x1*x3*zeta - thickness*x0 - x18)
	x25 = 1/(beta*x1*x19*zeta - x17 - x2)
	x26 = x22*x25
	x27 = lambda0*x11*x26
	x28 = 1/(np.pi*Phi0*lambda0*x1*x24*x6*x7 + np.pi*Phi0*lambda1*x1*x11*x20*x21 + np.pi*lambda0*lambda1*x1*x11*x4*x7*x8 + np.pi*lambda0*lambda1*x1*x21*x25*x7*x8 - x11*x14*x16*x24 - x14*x22*x23*x4 - x16*x20*x22*x6 - x23*x27)
	x29 = x12*x6
	x30 = x28*np.exp(Phi0*x)
	x31 = x10*x14
	x32 = x31*x4
	return x*x30*(Phi0*lambda0*lambda1*x10*x21*x25*x6 + Phi0*lambda0*lambda1*x10*x21*x4*x7 - lambda1*x14*x29*x4 - x12*x14*x26) + x25*x28*(x13*x22 - x22*x29)*np.exp(lambda0*x) + x28*x4*(Phi0*lambda0*x10*x6*x7 - x13*x14)*np.exp(lambda1*x) + x30*(lambda1*x11*x32 - x10*x27 - x22*x32 + x26*x31)

def g_x(x, kwargs):

	# Unpack kwargs
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	thickness = kwargs.get(DimensionsSymbols.thickness)
	radius = kwargs.get(DimensionsSymbols.radius)
	length = kwargs.get(DimensionsSymbols.length)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	zeta = kwargs.get(LaminateSymbols.zeta)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	beta = kwargs.get(LaminateSymbols.beta)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)

	x0 = Phi0*length
	x1 = np.exp(x0)
	x2 = np.exp(lambda0*length)
	x3 = 1/thickness
	x4 = discrete_load*x3*np.sin((1/2)*load_introduction_angle*trig_term)*(builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))/(radius*trig_term)
	x5 = x4/np.pi - 2*x4/(load_introduction_angle*number_of_loading_points)
	x6 = lambda0*x2
	x7 = x0*x1 + x1
	x8 = Phi0*x5
	x9 = x7*x8
	x10 = trig_term**2
	x11 = np.pi*x10
	x12 = Phi0*x11
	x13 = lambda0**4*zeta
	x14 = gamma*x10*zeta
	x15 = thickness*x14
	x16 = lambda0**2
	x17 = 1/(beta*thickness*x10*x16*zeta - thickness*x13 - x15)
	x18 = np.exp(lambda1*length)
	x19 = lambda1*x18
	x20 = lambda1**4*zeta
	x21 = lambda1**2
	x22 = 1/(beta*x10*x21*zeta - x14 - x20)
	x23 = 1/(beta*thickness*x10*x21*zeta - thickness*x20 - x15)
	x24 = 1/(beta*x10*x16*zeta - x13 - x14)
	x25 = 1/(np.pi*Phi0*lambda0*x1*x10*x2*x23 + np.pi*Phi0*lambda1*x10*x17*x18*x7 + np.pi*lambda0*lambda1*x10*x18*x2*x24*x3 + np.pi*lambda0*lambda1*x10*x2*x22*x3*x7 - lambda0*x11*x19*x24*x3*x7 - x1*x12*x17*x19 - x11*x19*x22*x3*x6 - x12*x23*x6*x7)
	return x25*(-x1*x19*x8 + x19*x9)*np.exp(lambda0*x) + x25*(Phi0*lambda0*x1*x2*x5 - x6*x9)*np.exp(lambda1*x)

def df_dx(x, kwargs):

	# Unpack kwargs
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	thickness = kwargs.get(DimensionsSymbols.thickness)
	radius = kwargs.get(DimensionsSymbols.radius)
	length = kwargs.get(DimensionsSymbols.length)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	zeta = kwargs.get(LaminateSymbols.zeta)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	beta = kwargs.get(LaminateSymbols.beta)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)

	x0 = Phi0*length
	x1 = np.exp(x0)
	x2 = np.exp(lambda1*length)
	x3 = lambda1*x2
	x4 = lambda0**4*zeta
	x5 = trig_term**2
	x6 = gamma*x5*zeta
	x7 = thickness*x6
	x8 = lambda0**2
	x9 = 1/(beta*thickness*x5*x8*zeta - thickness*x4 - x7)
	x10 = np.pi*x5
	x11 = Phi0*x10
	x12 = lambda1**4*zeta
	x13 = lambda1**2
	x14 = 1/(beta*x13*x5*zeta - x12 - x6)
	x15 = np.exp(lambda0*length)
	x16 = lambda0*x15
	x17 = x14*x16
	x18 = 1/thickness
	x19 = x10*x18
	x20 = 1/(beta*thickness*x13*x5*zeta - thickness*x12 - x7)
	x21 = 1/(beta*x5*x8*zeta - x4 - x6)
	x22 = x0*x1 + x1
	x23 = x16*x22
	x24 = lambda0*x21
	x25 = 1/(np.pi*Phi0*lambda0*x1*x15*x20*x5 + np.pi*Phi0*lambda1*x2*x22*x5*x9 + np.pi*lambda0*lambda1*x14*x15*x18*x22*x5 + np.pi*lambda0*lambda1*x15*x18*x2*x21*x5 - x1*x11*x3*x9 - x11*x20*x23 - x17*x19*x3 - x19*x22*x24*x3)
	x26 = discrete_load*x18*np.sin((1/2)*load_introduction_angle*trig_term)*(builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))/(radius*trig_term)
	x27 = x26/np.pi - 2*x26/(load_introduction_angle*number_of_loading_points)
	x28 = Phi0*x27
	x29 = x1*x28
	x30 = x22*x28
	x31 = lambda1*x14
	x32 = Phi0*x
	x33 = x25*np.exp(x32)
	x34 = x33*(Phi0*lambda0*lambda1*x1*x2*x21*x27 + Phi0*lambda0*lambda1*x14*x15*x2*x27 - x15*x24*x28*x3 - x16*x29*x31)
	x35 = x27*x3
	x36 = x24*x35
	return Phi0*x33*(x15*x36 - x17*x35 - x22*x36 + x23*x27*x31) + x24*x25*(-x29*x3 + x3*x30)*np.exp(lambda0*x) + x25*x31*(Phi0*lambda0*x1*x15*x27 - x16*x30)*np.exp(lambda1*x) + x32*x34 + x34

def d2f_dx2(x, kwargs):

	# Unpack kwargs
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	thickness = kwargs.get(DimensionsSymbols.thickness)
	radius = kwargs.get(DimensionsSymbols.radius)
	length = kwargs.get(DimensionsSymbols.length)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	zeta = kwargs.get(LaminateSymbols.zeta)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	beta = kwargs.get(LaminateSymbols.beta)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)

	x0 = lambda0**2
	x1 = lambda0**4*zeta
	x2 = trig_term**2
	x3 = gamma*x2*zeta
	x4 = 1/(beta*x0*x2*zeta - x1 - x3)
	x5 = np.exp(lambda1*length)
	x6 = lambda1*x5
	x7 = Phi0*length
	x8 = np.exp(x7)
	x9 = 1/thickness
	x10 = discrete_load*x9*np.sin((1/2)*load_introduction_angle*trig_term)*(builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))/(radius*trig_term)
	x11 = x10/np.pi - 2*x10/(load_introduction_angle*number_of_loading_points)
	x12 = Phi0*x11
	x13 = x12*x8
	x14 = x7*x8 + x8
	x15 = x12*x14
	x16 = np.pi*x2
	x17 = Phi0*x16
	x18 = thickness*x3
	x19 = 1/(beta*thickness*x0*x2*zeta - thickness*x1 - x18)
	x20 = lambda1**4*zeta
	x21 = lambda1**2
	x22 = 1/(beta*x2*x21*zeta - x20 - x3)
	x23 = np.exp(lambda0*length)
	x24 = lambda0*x23
	x25 = x16*x9
	x26 = 1/(beta*thickness*x2*x21*zeta - thickness*x20 - x18)
	x27 = x4*x6
	x28 = lambda0*x14*x27
	x29 = 1/(np.pi*Phi0*lambda0*x2*x23*x26*x8 + np.pi*Phi0*lambda1*x14*x19*x2*x5 + np.pi*lambda0*lambda1*x14*x2*x22*x23*x9 + np.pi*lambda0*lambda1*x2*x23*x4*x5*x9 - x14*x17*x24*x26 - x17*x19*x6*x8 - x22*x24*x25*x6 - x25*x28)
	x30 = Phi0*lambda0*lambda1*x11*x22*x23*x5 + Phi0*lambda0*lambda1*x11*x4*x5*x8 - lambda1*x13*x22*x24 - x12*x24*x27
	x31 = x29*np.exp(Phi0*x)
	x32 = Phi0**2*x31
	x33 = x11*x24
	x34 = x22*x33
	return 2*Phi0*x30*x31 + x*x30*x32 + x0*x29*x4*(-x13*x6 + x15*x6)*np.exp(lambda0*x) + x21*x22*x29*(Phi0*lambda0*x11*x23*x8 - x15*x24)*np.exp(lambda1*x) + x32*(lambda1*x14*x34 - x11*x28 + x27*x33 - x34*x6)
