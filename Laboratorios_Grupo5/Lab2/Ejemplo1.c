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
int
main(void)
{
	uint32_t ui32SysClock;  // configuracion del sistem de reloj
	ui32SysClock = SysCtlClockFreqSet(
        SYSCTL_XTAL_25MHZ |
        SYSCTL_OSC_MAIN |
        SYSCTL_USE_PLL |
        SYSCTL_CFG_VCO_480,
        120000000
    );
    //
    // Activar el puerto GPIO N.
    //
    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPION);

    //
    // Esperar hasta que el puerto N esté listo.
    //
    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION))
    {
    }

    //
    // Configurar PN0 y PN1 como salidas digitales.
    //
    GPIOPinTypeGPIOOutput(
        GPIO_PORTN_BASE,
        GPIO_PIN_0 | GPIO_PIN_1
    );

    //
    // Repetir la secuencia para siempre.
    //
    while(1)
    {
        //
        // Encender solamente PN0.
        //
        GPIOPinWrite(
            GPIO_PORTN_BASE,
            GPIO_PIN_0 | GPIO_PIN_1,
            GPIO_PIN_0
        );

        //
        // Esperar aproximadamente un segundo.
        //
        SysCtlDelay(ui32SysClock / 3);

        //
        // Encender PN0 y PN1.
        //
        GPIOPinWrite(
            GPIO_PORTN_BASE,
            GPIO_PIN_0 | GPIO_PIN_1,
            GPIO_PIN_0 | GPIO_PIN_1
        );

        //
        // Esperar un segundo para observar ambos LED encendidos.
        //
        SysCtlDelay(ui32SysClock / 3);

        //
        // Apagar PN0 y PN1.
        //
        GPIOPinWrite(
            GPIO_PORTN_BASE,
            GPIO_PIN_0 | GPIO_PIN_1,
            0
        );

        //
        // Esperar un segundo antes de repetir.
        //
        SysCtlDelay(ui32SysClock / 3);
    }

}
