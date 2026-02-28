# SNMP MIB module (CISCO-UDP-STD-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UDP-STD-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:46 2026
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

ciscoUdpStdCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 482)
)
if mibBuilder.loadTexts:
    ciscoUdpStdCapability.setRevisions(
        ("2008-06-30 00:00",
         "2006-11-08 00:00",
         "2006-05-26 00:00",
         "2006-02-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoUdpStdCapability.setLastUpdated("200806300000Z")
if mibBuilder.loadTexts:
    ciscoUdpStdCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUdpStdCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoUdpStdCapability.setDescription("Agent capabilities for UDP-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoUdpStdCapIOSXRV3R2CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 482, 1)
)
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R2CRS1.setProductRelease("Cisco IOS XR 3.2.0 for CRS-1")
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R2CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R2CRS1.setDescription("UDP-MIB capabilities for IOS XR release 3.2.0")

ciscoUdpStdCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 482, 2)
)
if mibBuilder.loadTexts:
    ciscoUdpStdCapACSWV03R000.setProductRelease("""\
ACSW (Application Control Software) 3.0
                     for Application Control Engine(ACE) 
                     Service Module.""")
if mibBuilder.loadTexts:
    ciscoUdpStdCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdpStdCapACSWV03R000.setDescription("UDP-MIB capabilities for ACSW 3.0")

ciscoUdpStdCapIOSXRV3R4CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 482, 3)
)
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R4CRS1.setProductRelease("Cisco IOS XR 3.4 for CRS-1")
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R4CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdpStdCapIOSXRV3R4CRS1.setDescription("UDP-MIB capabilities for IOS XR release 3.4")

ciscoUdpStdCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 482, 4)
)
if mibBuilder.loadTexts:
    ciscoUdpStdCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance.""")
if mibBuilder.loadTexts:
    ciscoUdpStdCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdpStdCapc4710aceVA1R700.setDescription("UDP-MIB capabilities for ACSW A1(7).")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UDP-STD-CAPABILITY",
    **{"ciscoUdpStdCapability": ciscoUdpStdCapability,
       "ciscoUdpStdCapIOSXRV3R2CRS1": ciscoUdpStdCapIOSXRV3R2CRS1,
       "ciscoUdpStdCapACSWV03R000": ciscoUdpStdCapACSWV03R000,
       "ciscoUdpStdCapIOSXRV3R4CRS1": ciscoUdpStdCapIOSXRV3R4CRS1,
       "ciscoUdpStdCapc4710aceVA1R700": ciscoUdpStdCapc4710aceVA1R700}
)
