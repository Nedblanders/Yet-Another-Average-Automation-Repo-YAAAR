# SNMP MIB module (CISCO-RMON-CONFIG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RMON-CONFIG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:29 2026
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

ciscoRmonConfigCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 346)
)
if mibBuilder.loadTexts:
    ciscoRmonConfigCapability.setRevisions(
        ("2008-10-28 00:00",
         "2008-05-09 00:00",
         "2007-06-28 00:00",
         "2006-01-18 00:00",
         "2005-08-24 10:00",
         "2004-03-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRmonConfigCapability.setLastUpdated("200810280000Z")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapability.setDescription("The capabilities description of CISCO-RMON-CONFIG-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRmonConfigCapV12R0111ECat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 1)
)
if mibBuilder.loadTexts:
    ciscoRmonConfigCapV12R0111ECat6K.setProductRelease("""\
Cisco IOS 12.1(11E) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapV12R0111ECat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRmonConfigCapV12R0111ECat6K.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

ciscoRmonConfigCapCatOSV6R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 2)
)
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV6R0301.setProductRelease("Cisco CatOS 6.3(1).")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV6R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV6R0301.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

ciscoRmonConfigCapCatOSV08R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 3)
)
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV08R0501.setProductRelease("Cisco CatOS 8.5(1).")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV08R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRmonConfigCapCatOSV08R0501.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

crcCapV12R0218SXDPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 4)
)
if mibBuilder.loadTexts:
    crcCapV12R0218SXDPCat6k.setProductRelease("""\
Cisco IOS 12.2(18)SXD on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    crcCapV12R0218SXDPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crcCapV12R0218SXDPCat6k.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

crcCapV12R0218SXEPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 5)
)
if mibBuilder.loadTexts:
    crcCapV12R0218SXEPCat6k.setProductRelease("""\
Cisco IOS 12.2(18)SXE on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    crcCapV12R0218SXEPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crcCapV12R0218SXEPCat6k.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

crcCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 6)
)
if mibBuilder.loadTexts:
    crcCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    crcCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crcCapV12R0233SXHPCat6k.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

ciscoRmonConfigCapSanOSV34R1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 7)
)
if mibBuilder.loadTexts:
    ciscoRmonConfigCapSanOSV34R1.setProductRelease("Cisco SanOS 3.4(1) on MDS9000 Storage Switches.")
if mibBuilder.loadTexts:
    ciscoRmonConfigCapSanOSV34R1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRmonConfigCapSanOSV34R1.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")

crcCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 346, 8)
)
if mibBuilder.loadTexts:
    crcCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    crcCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crcCapV12R0233SXIPCat6K.setDescription("CISCO-RMON-CONFIG-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RMON-CONFIG-CAPABILITY",
    **{"ciscoRmonConfigCapability": ciscoRmonConfigCapability,
       "ciscoRmonConfigCapV12R0111ECat6K": ciscoRmonConfigCapV12R0111ECat6K,
       "ciscoRmonConfigCapCatOSV6R0301": ciscoRmonConfigCapCatOSV6R0301,
       "ciscoRmonConfigCapCatOSV08R0501": ciscoRmonConfigCapCatOSV08R0501,
       "crcCapV12R0218SXDPCat6k": crcCapV12R0218SXDPCat6k,
       "crcCapV12R0218SXEPCat6k": crcCapV12R0218SXEPCat6k,
       "crcCapV12R0233SXHPCat6k": crcCapV12R0233SXHPCat6k,
       "ciscoRmonConfigCapSanOSV34R1": ciscoRmonConfigCapSanOSV34R1,
       "crcCapV12R0233SXIPCat6K": crcCapV12R0233SXIPCat6K}
)
