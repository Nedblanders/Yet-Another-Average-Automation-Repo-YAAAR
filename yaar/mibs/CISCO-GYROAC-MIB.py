# SNMP MIB module (CISCO-GYROAC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GYROAC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:36 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoGyroacMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 859)
)
if mibBuilder.loadTexts:
    ciscoGyroacMIB.setRevisions(
        ("2019-01-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoGyroacMIB.setLastUpdated("201901090000Z")
if mibBuilder.loadTexts:
    ciscoGyroacMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGyroacMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ir800@cisco.com")
if mibBuilder.loadTexts:
    ciscoGyroacMIB.setDescription("This MIB module defines management objects for monitoring of Gyroscope andvAccelerometer for IR8x9 routers. Gyroscope feature provides information about Gyroscope data shows G-X, Y, Z (3D gyroscope data) in mdps (milli Degrees Per Second) and accelerometer feature provides information about XL-X, Y, Z (3D accelerator data) in unit mg(milligram). Accelerometer and Gyroscope functionality tracks the speed and angular movement of the device. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** gyro - Gyroscope sensor of IR8x9 routers")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGyroacMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGyroacMIBObjects = _CiscoGyroacMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 859, 0)
)
_CiscoGyro_Type = OctetString
_CiscoGyro_Object = MibScalar
ciscoGyro = _CiscoGyro_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 859, 0, 1),
    _CiscoGyro_Type()
)
ciscoGyro.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoGyro.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGyro.setDescription("An entry containing the management information for a particular sensor gyroscope and accelerometer")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GYROAC-MIB",
    **{"ciscoGyroacMIB": ciscoGyroacMIB,
       "ciscoGyroacMIBObjects": ciscoGyroacMIBObjects,
       "ciscoGyro": ciscoGyro}
)
