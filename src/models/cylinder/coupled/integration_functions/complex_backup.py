import math
import builtins

import numpy as np

from src.models.cylinder.coupled.symbols import CoordinateSymbols, DimensionsSymbols, LoadingSymbols, LaminateSymbols, SolutionSymbols

def f_x(x, kwargs):

	# Unpack kwargs
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	zeta = kwargs.get(LaminateSymbols.zeta)
	length = kwargs.get(DimensionsSymbols.length)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	beta = kwargs.get(LaminateSymbols.beta)
	radius = kwargs.get(DimensionsSymbols.radius)

	x0 = trig_term**2
	x1 = gamma*x0*zeta
	x2 = 1/(beta*lambda1**2*x0*zeta - lambda1**4*zeta - x1)
	x3 = Phi0*length
	x4 = np.exp(x3)
	x5 = Phi0*x4
	x6 = np.exp(lambda0*length)
	x7 = lambda0*x6
	x8 = 1/load_introduction_angle
	x9 = 1/number_of_loading_points
	x10 = 1/radius
	x11 = 1/trig_term
	x12 = (builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))
	x13 = np.sin((1/2)*load_introduction_angle*trig_term)
	x14 = 2*discrete_load*x10*x11*x12*x13*x8*x9
	x15 = x14*x7
	x16 = x3*x4 + x4
	x17 = Phi0*x16
	x18 = np.pi*x0
	x19 = 1/(beta*lambda0**2*x0*zeta - lambda0**4*zeta - x1)
	x20 = np.exp(lambda1*length)
	x21 = lambda1*x20
	x22 = x19*x21
	x23 = x2*x7
	x24 = 1/(np.pi*Phi0*lambda0*x0*x2*x4*x6 + np.pi*Phi0*lambda1*x0*x16*x19*x20 + np.pi*lambda0*lambda1*x0*x16*x2*x6 + np.pi*lambda0*lambda1*x0*x19*x20*x6 - lambda0*x16*x18*x22 - x17*x18*x23 - x18*x21*x23 - x18*x22*x5)
	x25 = x14*x21
	x26 = x15*x22
	x27 = x14*x23
	x28 = x24*np.exp(Phi0*x)
	return x*x28*(-Phi0*x23*x25 + Phi0*x26 - lambda0*x14*x22*x5 + lambda1*x27*x5) + x19*x24*(2*Phi0*discrete_load*lambda1*x10*x11*x12*x13*x20*x4*x8*x9 - x17*x25)*np.exp(lambda0*x) + x2*x24*(x15*x17 - x15*x5)*np.exp(lambda1*x) + x28*(2*discrete_load*lambda0*lambda1*x10*x11*x12*x13*x16*x19*x20*x8*x9 + 2*discrete_load*lambda0*lambda1*x10*x11*x12*x13*x2*x20*x6*x8*x9 - lambda1*x16*x27 - x26)

def g_x(x, kwargs):

	# Unpack kwargs
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	zeta = kwargs.get(LaminateSymbols.zeta)
	length = kwargs.get(DimensionsSymbols.length)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	beta = kwargs.get(LaminateSymbols.beta)
	radius = kwargs.get(DimensionsSymbols.radius)

	x0 = Phi0*length
	x1 = np.exp(x0)
	x2 = Phi0*x1
	x3 = np.exp(lambda0*length)
	x4 = 1/load_introduction_angle
	x5 = 1/number_of_loading_points
	x6 = 1/radius
	x7 = 1/trig_term
	x8 = (builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))
	x9 = np.sin((1/2)*load_introduction_angle*trig_term)
	x10 = 2*discrete_load*x4*x5*x6*x7*x8*x9
	x11 = lambda0*x10*x3
	x12 = x0*x1 + x1
	x13 = Phi0*x12
	x14 = trig_term**2
	x15 = np.pi*x14
	x16 = gamma*x14*zeta
	x17 = 1/(beta*lambda0**2*x14*zeta - lambda0**4*zeta - x16)
	x18 = np.exp(lambda1*length)
	x19 = x17*x18
	x20 = 1/(beta*lambda1**2*x14*zeta - lambda1**4*zeta - x16)
	x21 = lambda0*x15
	x22 = x20*x21*x3
	x23 = lambda1*x12
	x24 = 1/(np.pi*Phi0*lambda0*x1*x14*x20*x3 + np.pi*Phi0*lambda1*x12*x14*x17*x18 + np.pi*lambda0*lambda1*x12*x14*x20*x3 + np.pi*lambda0*lambda1*x14*x17*x18*x3 - lambda1*x15*x19*x2 - lambda1*x18*x22 - x13*x22 - x19*x21*x23)
	return x24*(x11*x13 - x11*x2)*np.exp(lambda1*x) + x24*(2*Phi0*discrete_load*lambda1*x1*x18*x4*x5*x6*x7*x8*x9 - Phi0*x10*x18*x23)*np.exp(lambda0*x)

def df_dx(x, kwargs):

	# Unpack kwargs
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	zeta = kwargs.get(LaminateSymbols.zeta)
	length = kwargs.get(DimensionsSymbols.length)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	beta = kwargs.get(LaminateSymbols.beta)
	radius = kwargs.get(DimensionsSymbols.radius)

	x0 = Phi0*length
	x1 = np.exp(x0)
	x2 = Phi0*x1
	x3 = trig_term**2
	x4 = gamma*x3*zeta
	x5 = 1/(beta*lambda0**2*x3*zeta - lambda0**4*zeta - x4)
	x6 = np.pi*x3
	x7 = np.exp(lambda1*length)
	x8 = lambda1*x7
	x9 = x6*x8
	x10 = 1/(beta*lambda1**2*x3*zeta - lambda1**4*zeta - x4)
	x11 = lambda1*x10
	x12 = np.exp(lambda0*length)
	x13 = lambda0*x12
	x14 = x13*x6
	x15 = x0*x1 + x1
	x16 = Phi0*x15
	x17 = lambda0*x5
	x18 = 1/(np.pi*Phi0*lambda0*x1*x10*x12*x3 + np.pi*Phi0*lambda1*x15*x3*x5*x7 + np.pi*lambda0*lambda1*x10*x12*x15*x3 + np.pi*lambda0*lambda1*x12*x3*x5*x7 - x10*x14*x16 - x11*x14*x7 - x15*x17*x9 - x2*x5*x9)
	x19 = 1/load_introduction_angle
	x20 = 1/number_of_loading_points
	x21 = 1/radius
	x22 = 1/trig_term
	x23 = np.sin((1/2)*load_introduction_angle*trig_term)
	x24 = (builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))
	x25 = 2*discrete_load*x19*x20*x21*x22*x23*x24
	x26 = x25*x8
	x27 = x13*x25
	x28 = x2*x27
	x29 = x12*x17*x26
	x30 = x11*x27
	x31 = Phi0*x
	x32 = x18*np.exp(x31)
	x33 = x32*(Phi0*x29 - Phi0*x30*x7 + x11*x28 - x17*x2*x26)
	return Phi0*x32*(2*discrete_load*lambda0*lambda1*x10*x12*x19*x20*x21*x22*x23*x24*x7 + 2*discrete_load*lambda0*lambda1*x15*x19*x20*x21*x22*x23*x24*x5*x7 - x15*x30 - x29) + x11*x18*(x16*x27 - x28)*np.exp(lambda1*x) + x17*x18*(2*Phi0*discrete_load*lambda1*x1*x19*x20*x21*x22*x23*x24*x7 - x16*x26)*np.exp(lambda0*x) + x31*x33 + x33

def d2f_dx2(x, kwargs):

	# Unpack kwargs
	lambda1 = kwargs.get(SolutionSymbols.lambda1)
	number_of_loading_points = kwargs.get(LoadingSymbols.number_of_loading_points)
	gamma = kwargs.get(LaminateSymbols.gamma)
	lambda0 = kwargs.get(SolutionSymbols.lambda0)
	section_angle = kwargs.get(LoadingSymbols.section_angle)
	discrete_load = kwargs.get(LoadingSymbols.discrete_load)
	trig_term = kwargs.get(CoordinateSymbols.trig_term)
	zeta = kwargs.get(LaminateSymbols.zeta)
	length = kwargs.get(DimensionsSymbols.length)
	Phi0 = kwargs.get(SolutionSymbols.Phi0)
	load_introduction_angle = kwargs.get(LoadingSymbols.load_introduction_angle)
	beta = kwargs.get(LaminateSymbols.beta)
	radius = kwargs.get(DimensionsSymbols.radius)

	x0 = lambda0**2
	x1 = trig_term**2
	x2 = gamma*x1*zeta
	x3 = 1/(beta*x0*x1*zeta - lambda0**4*zeta - x2)
	x4 = 1/load_introduction_angle
	x5 = 1/number_of_loading_points
	x6 = 1/radius
	x7 = 1/trig_term
	x8 = Phi0*length
	x9 = np.exp(x8)
	x10 = np.exp(lambda1*length)
	x11 = np.sin((1/2)*load_introduction_angle*trig_term)
	x12 = (builtins.sum(np.cos(i*section_angle*trig_term) for i in range(0, number_of_loading_points - 1+1)))
	x13 = x8*x9 + x9
	x14 = lambda1*x13
	x15 = 2*Phi0
	x16 = discrete_load*x11*x12*x4*x5*x6*x7
	x17 = x15*x16
	x18 = np.pi*Phi0*x1
	x19 = x10*x3
	x20 = lambda1*x9
	x21 = np.pi*x1
	x22 = lambda1**2
	x23 = 1/(beta*x1*x22*zeta - lambda1**4*zeta - x2)
	x24 = np.exp(lambda0*length)
	x25 = lambda0*x24
	x26 = lambda1*x25
	x27 = x10*x23*x26
	x28 = x23*x25
	x29 = 1/(np.pi*Phi0*lambda0*x1*x23*x24*x9 + np.pi*Phi0*lambda1*x1*x10*x13*x3 + np.pi*lambda0*lambda1*x1*x10*x24*x3 + np.pi*lambda0*lambda1*x1*x13*x23*x24 - lambda0*x14*x19*x21 - x13*x18*x28 - x18*x19*x20 - x21*x27)
	x30 = x25*x9
	x31 = x19*x26
	x32 = -lambda0*x17*x19*x20 + lambda1*x17*x23*x30 - x17*x27 + x17*x31
	x33 = x29*np.exp(Phi0*x)
	x34 = Phi0**2*x33
	x35 = 2*x16
	return x*x32*x34 + x0*x29*x3*(2*Phi0*discrete_load*lambda1*x10*x11*x12*x4*x5*x6*x7*x9 - x10*x14*x17)*np.exp(lambda0*x) + x15*x32*x33 + x22*x23*x29*(x13*x17*x25 - x17*x30)*np.exp(lambda1*x) + x34*(2*discrete_load*lambda0*lambda1*x10*x11*x12*x13*x3*x4*x5*x6*x7 + 2*discrete_load*lambda0*lambda1*x10*x11*x12*x23*x24*x4*x5*x6*x7 - x14*x28*x35 - x31*x35)
