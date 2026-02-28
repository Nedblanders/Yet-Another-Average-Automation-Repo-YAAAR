# SNMP MIB module (CISCO-ENTITY-SENSOR-RFC-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-SENSOR-RFC-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:00 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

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

ciscoEntitySensorRfcCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 430)
)
if mibBuilder.loadTexts:
    ciscoEntitySensorRfcCapability.setRevisions(
        ("2008-02-08 00:00",
         "2006-05-31 00:00",
         "2005-01-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntitySensorRfcCapability.setLastUpdated("200802080000Z")
if mibBuilder.loadTexts:
    ciscoEntitySensorRfcCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntitySensorRfcCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntitySensorRfcCapability.setDescription("The capabilities description of ENTITY-SENSOR-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cEntSensorRfcCapCatOSV08R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 430, 1)
)
if mibBuilder.loadTexts:
    cEntSensorRfcCapCatOSV08R0501.setProductRelease("Cisco CatOS 8.5(1).")
if mibBuilder.loadTexts:
    cEntSensorRfcCapCatOSV08R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntSensorRfcCapCatOSV08R0501.setDescription("ENTITY-SENSOR-MIB capabilities.")

cEntSensorRfcCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 430, 2)
)
if mibBuilder.loadTexts:
    cEntSensorRfcCapACSWV03R000.setProductRelease("""\
ACSW (Application Control Software) 3.0
                    for Application Control Engine(ACE) 
                    Service Module.""")
if mibBuilder.loadTexts:
    cEntSensorRfcCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntSensorRfcCapACSWV03R000.setDescription("ENTITY-SENSOR-MIB capabilities.")

cEntSensorRfcCapc4710aceVA1R70 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 430, 3)
)
if mibBuilder.loadTexts:
    cEntSensorRfcCapc4710aceVA1R70.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance.""")
if mibBuilder.loadTexts:
    cEntSensorRfcCapc4710aceVA1R70.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntSensorRfcCapc4710aceVA1R70.setDescription("ENTITY-SENSOR-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-SENSOR-RFC-CAPABILITY",
    **{"ciscoEntitySensorRfcCapability": ciscoEntitySensorRfcCapability,
       "cEntSensorRfcCapCatOSV08R0501": cEntSensorRfcCapCatOSV08R0501,
       "cEntSensorRfcCapACSWV03R000": cEntSensorRfcCapACSWV03R000,
       "cEntSensorRfcCapc4710aceVA1R70": cEntSensorRfcCapc4710aceVA1R70}
)
