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
MostrarEstado(uint32_t estado)
{
    //
    // Primero apagar los cuatro LED.
    //
    GPIOPinWrite(
        GPIO_PORTN_BASE,
        GPIO_PIN_0 | GPIO_PIN_1,
        0
    );

    GPIOPinWrite(
        GPIO_PORTF_BASE,
        GPIO_PIN_0 | GPIO_PIN_4,
        0
    );

    //
    // Encender solamente el LED correspondiente al estado.
    //
    switch(estado)
    {
        case 1:
            //
            // D1: PN1.
            //
            GPIOPinWrite(
                GPIO_PORTN_BASE,
                GPIO_PIN_1,
                GPIO_PIN_1
            );
            break;

        case 2:
            //
            // D2: PN0.
            //
            GPIOPinWrite(
                GPIO_PORTN_BASE,
                GPIO_PIN_0,
                GPIO_PIN_0
            );
            break;

        case 3:
            //
            // D3: PF4.
            //
            GPIOPinWrite(
                GPIO_PORTF_BASE,
                GPIO_PIN_4,
                GPIO_PIN_4
            );
            break;

        case 4:
            //
            // D4: PF0.
            //
            GPIOPinWrite(
                GPIO_PORTF_BASE,
                GPIO_PIN_0,
                GPIO_PIN_0
            );
            break;

        default:
            //
            // Si el estado no está entre 1 y 4,
            // los LED permanecen apagados.
            //
            break;
    }
}

int
main(void)
{
    uint32_t ui32SysClock;
    uint32_t estado;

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
    // Activar los puertos utilizados por los cuatro LED.
    //
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPION);
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOF);

    //
    // Esperar hasta que los puertos estén listos.
    //
    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION))
    {
    }

    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOF))
    {
    }

    //
    // Configurar PN0 y PN1 como salidas.
    //
    GPIOPinTypeGPIOOutput(
        GPIO_PORTN_BASE,
        GPIO_PIN_0 | GPIO_PIN_1
    );

    //
    // Configurar PF0 y PF4 como salidas.
    //
    GPIOPinTypeGPIOOutput(
        GPIO_PORTF_BASE,
        GPIO_PIN_0 | GPIO_PIN_4
    );

    //
    // Repetir la secuencia indefinidamente.
    //
    while(1)
    {
        for(estado = 1; estado <= 4; estado++)
        {
            MostrarEstado(estado);

            //
            // Esperar aproximadamente dos segundos.
            //
            SysCtlDelay((ui32SysClock / 3) * 2);
        }
    }
}

