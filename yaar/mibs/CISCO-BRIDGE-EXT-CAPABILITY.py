# SNMP MIB module (CISCO-BRIDGE-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BRIDGE-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:17 2026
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

ciscoBridgeExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 459)
)
if mibBuilder.loadTexts:
    ciscoBridgeExtCapability.setRevisions(
        ("2013-07-26 00:00",
         "2010-11-18 00:00",
         "2009-07-24 00:00",
         "2007-07-03 00:00",
         "2005-10-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBridgeExtCapability.setLastUpdated("201307260000Z")
if mibBuilder.loadTexts:
    ciscoBridgeExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBridgeExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBridgeExtCapability.setDescription("Agent capabilities for CISCO-BRIDGE-EXT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cbeCapV12R0218SXEPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 459, 1)
)
if mibBuilder.loadTexts:
    cbeCapV12R0218SXEPCat6K.setProductRelease("""\
Cisco IOS 12.2(18)SXE on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cbeCapV12R0218SXEPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cbeCapV12R0218SXEPCat6K.setDescription("CISCO-BRIDGE-EXT-MIB agent capabilities.")

cbeCapV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 459, 2)
)
if mibBuilder.loadTexts:
    cbeCapV12R0233SXHPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cbeCapV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cbeCapV12R0233SXHPCat6K.setDescription("CISCO-BRIDGE-EXT-MIB agent capabilities.")

cbeCapV12R0250SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 459, 3)
)
if mibBuilder.loadTexts:
    cbeCapV12R0250SYPCat6K.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cbeCapV12R0250SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cbeCapV12R0250SYPCat6K.setDescription("CISCO-BRIDGE-EXT-MIB agent capabilities.")

cbeCapNxOSV06R0202PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 459, 4)
)
if mibBuilder.loadTexts:
    cbeCapNxOSV06R0202PN7k.setProductRelease("""\
Cisco NX-OS 6.2(2) on Nexus 7000 
                        series devices.""")
if mibBuilder.loadTexts:
    cbeCapNxOSV06R0202PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cbeCapNxOSV06R0202PN7k.setDescription("CISCO-BRIDGE-EXT-MIB agent capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BRIDGE-EXT-CAPABILITY",
    **{"ciscoBridgeExtCapability": ciscoBridgeExtCapability,
       "cbeCapV12R0218SXEPCat6K": cbeCapV12R0218SXEPCat6K,
       "cbeCapV12R0233SXHPCat6K": cbeCapV12R0233SXHPCat6K,
       "cbeCapV12R0250SYPCat6K": cbeCapV12R0250SYPCat6K,
       "cbeCapNxOSV06R0202PN7k": cbeCapNxOSV06R0202PN7k}
)
