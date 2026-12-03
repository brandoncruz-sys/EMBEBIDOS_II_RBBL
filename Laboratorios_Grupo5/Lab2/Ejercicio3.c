//*****************************************************************************
//
// test_project.c - Simple example to blink the on-board LED.
//
// Copyright (c) 2013-2020 Texas Instruments Incorporated.  All rights reserved.
// Software License Agreement
// 
// Texas Instruments (TI) is supplying this software for use solely and
// exclusively on TI's microcontroller products. The software is owned by
// TI and/or its suppliers, and is protected under applicable copyright
// laws. You may not combine this software with "viral" open-source
// software in order to form a larger program.
// 
// THIS SOFTWARE IS PROVIDED "AS IS" AND WITH ALL FAULTS.
// NO WARRANTIES, WHETHER EXPRESS, IMPLIED OR STATUTORY, INCLUDING, BUT
// NOT LIMITED TO, IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
// A PARTICULAR PURPOSE APPLY TO THIS SOFTWARE. TI SHALL NOT, UNDER ANY
// CIRCUMSTANCES, BE LIABLE FOR SPECIAL, INCIDENTAL, OR CONSEQUENTIAL
// DAMAGES, FOR ANY REASON WHATSOEVER.
// 
// This is part of revision 2.2.0.295 of the EK-TM4C1294XL Firmware Package.
//
//*****************************************************************************

#include <stdint.h>
#include <stdbool.h>
#include "inc/hw_memmap.h"
#include "driverlib/debug.h"
#include "driverlib/gpio.h"
#include "driverlib/sysctl.h"

//*****************************************************************************
//
//! \addtogroup example_list
//! <h1>test_project (test_project)</h1>
//!
//! A very simple example that blinks the on-board LED using direct register
//! access.
//
//*****************************************************************************

//*****************************************************************************
//
// The error routine that is called if the driver library encounters an error.
//
//*****************************************************************************
#ifdef DEBUG
void
__error__(char *pcFilename, uint32_t ui32Line)
{
    while(1);
}
#endif

//*****************************************************************************
//
// Blink the on-board LED.
//
//*****************************************************************************
void
MostrarContador(int contador)
{
    uint32_t valorPuertoN = 0;
    uint32_t valorPuertoF = 0;

    //
    // Bit 0: valor 1, representado por PN1 / D1.
    //
    if(contador & 0x01)
    {
        valorPuertoN |= GPIO_PIN_1;
    }

    //
    // Bit 1: valor 2, representado por PN0 / D2.
    //
    if(contador & 0x02)
    {
        valorPuertoN |= GPIO_PIN_0;
    }

    //
    // Bit 2: valor 4, representado por PF4 / D3.
    //
    if(contador & 0x04)
    {
        valorPuertoF |= GPIO_PIN_4;
    }

    //
    // Bit 3: valor 8, representado por PF0 / D4.
    //
    if(contador & 0x08)
    {
        valorPuertoF |= GPIO_PIN_0;
    }

    //
    // Mostrar el valor calculado en los LED.
    //
    GPIOPinWrite(
        GPIO_PORTN_BASE,
        GPIO_PIN_0 | GPIO_PIN_1,
        valorPuertoN
    );

    GPIOPinWrite(
        GPIO_PORTF_BASE,
        GPIO_PIN_0 | GPIO_PIN_4,
        valorPuertoF
    );
}

int
main(void)
{
    uint32_t ui32SysClock;
    int contador = 0;

    //
    // Configurar el reloj del sistema a 120 MHz.
    //
    ui32SysClock = SysCtlClockFreqSet(
        SYSCTL_XTAL_25MHZ |
        SYSCTL_OSC_MAIN |
        SYSCTL_USE_PLL |
        SYSCTL_CFG_VCO_480,
        120000000
    );

    //
    // Activar los puertos N, F y J.
    //
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPION);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOF);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOJ);

    //
    // Esperar hasta que los puertos estén listos.
    //
    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION))
    {
    }

    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOF))
    {
    }

    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOJ))
    {
    }

    //
    // Configurar los cuatro LED como salidas.
    //
    GPIOPinTypeGPIOOutput(
        GPIO_PORTN_BASE,
        GPIO_PIN_0 | GPIO_PIN_1
    );

    GPIOPinTypeGPIOOutput(
        GPIO_PORTF_BASE,
        GPIO_PIN_0 | GPIO_PIN_4
    );

    //
    // Configurar los dos botones como entradas.
    //
    GPIOPinTypeGPIOInput(
        GPIO_PORTJ_BASE,
        GPIO_PIN_0 | GPIO_PIN_1
    );

    //
    // Habilitar las resistencias pull-up internas.
    //
    GPIOPadConfigSet(
        GPIO_PORTJ_BASE,
        GPIO_PIN_0 | GPIO_PIN_1,
        GPIO_STRENGTH_2MA,
        GPIO_PIN_TYPE_STD_WPU
    );

    //
    // Mostrar inicialmente el número cero.
    //
    MostrarContador(contador);

    while(1)
    {
        //
        // USR_SW1 / PJ0: aumentar el contador.
        //
        if(GPIOPinRead(GPIO_PORTJ_BASE, GPIO_PIN_0) == 0)
        {
            if(contador < 15)
            {
                contador++;
            }

            MostrarContador(contador);

            //
            // Retardo para el rebote mecánico.
            //
            SysCtlDelay(ui32SysClock / 300);

            //
            // Esperar hasta soltar el botón.
            //
            while(GPIOPinRead(GPIO_PORTJ_BASE, GPIO_PIN_0) == 0)
            {
            }

            SysCtlDelay(ui32SysClock / 300);
        }

        //
        // USR_SW2 / PJ1: disminuir el contador.
        //
        else if(GPIOPinRead(GPIO_PORTJ_BASE, GPIO_PIN_1) == 0)
        {
            if(contador > 0)
            {
                contador--;
            }

            MostrarContador(contador);

            //
            // Retardo para el rebote mecánico.
            //
            SysCtlDelay(ui32SysClock / 300);

            //
            // Esperar hasta soltar el botón.
            //
            while(GPIOPinRead(GPIO_PORTJ_BASE, GPIO_PIN_1) == 0)
            {
            }

            SysCtlDelay(ui32SysClock / 300);
        }
    }
}