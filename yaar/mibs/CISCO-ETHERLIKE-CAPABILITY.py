# SNMP MIB module (CISCO-ETHERLIKE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ETHERLIKE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:49 2026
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

ciscoEtherlikeCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 130)
)
if mibBuilder.loadTexts:
    ciscoEtherlikeCapability.setRevisions(
        ("2011-04-01 00:00",
         "2010-10-29 00:00",
         "2010-03-17 00:00",
         "2007-07-03 00:00",
         "2003-09-08 00:00",
         "2000-01-21 14:00")
    )
if mibBuilder.loadTexts:
    ciscoEtherlikeCapability.setLastUpdated("201104010000Z")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ethermibs@cisco.com cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapability.setDescription("Agent capabilities for EtherLike-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoEtherlikeCapabilityV12R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 1)
)
if mibBuilder.loadTexts:
    ciscoEtherlikeCapabilityV12R01.setProductRelease("Cisco IOS 12.1")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapabilityV12R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEtherlikeCapabilityV12R01.setDescription("IOS 12.1 Ethernet MIB capabilities.")

ciscoEtherlikeCapV12R0111bEX = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 2)
)
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0111bEX.setProductRelease("""\
Cisco IOS 12.1(11b)EX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0111bEX.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0111bEX.setDescription("EtherLike-MIB capabilities")

ciscoEtherlikeCapV12R0214SX = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 3)
)
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0214SX.setProductRelease("""\
Cisco IOS 12.2(14)SX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0214SX.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV12R0214SX.setDescription("EtherLike-MIB capabilities.")

ciscoEtherlikeCapV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 4)
)
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEtherlikeCapV08R0101.setDescription("EtherLike-MIB capabilities")

cEtherlikeCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 5)
)
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXHPCat6k.setDescription("EtherLike-MIB capabilities.")

cEtherlikeCapV12R0233SXI4PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 6)
)
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXI4PCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI4 on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXI4PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0233SXI4PCat6K.setDescription("EtherLike-MIB capabilities.")

cEtherlikeCapV12R0250SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 7)
)
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0250SYPCat6K.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0250SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEtherlikeCapV12R0250SYPCat6K.setDescription("EtherLike-MIB capabilities.")

cEtherlikeCapV15R0002SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 130, 8)
)
if mibBuilder.loadTexts:
    cEtherlikeCapV15R0002SGPCat4K.setProductRelease("Cisco IOS 15.0(2)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cEtherlikeCapV15R0002SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEtherlikeCapV15R0002SGPCat4K.setDescription("EtherLike-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ETHERLIKE-CAPABILITY",
    **{"ciscoEtherlikeCapability": ciscoEtherlikeCapability,
       "ciscoEtherlikeCapabilityV12R01": ciscoEtherlikeCapabilityV12R01,
       "ciscoEtherlikeCapV12R0111bEX": ciscoEtherlikeCapV12R0111bEX,
       "ciscoEtherlikeCapV12R0214SX": ciscoEtherlikeCapV12R0214SX,
       "ciscoEtherlikeCapV08R0101": ciscoEtherlikeCapV08R0101,
       "cEtherlikeCapV12R0233SXHPCat6k": cEtherlikeCapV12R0233SXHPCat6k,
       "cEtherlikeCapV12R0233SXI4PCat6K": cEtherlikeCapV12R0233SXI4PCat6K,
       "cEtherlikeCapV12R0250SYPCat6K": cEtherlikeCapV12R0250SYPCat6K,
       "cEtherlikeCapV15R0002SGPCat4K": cEtherlikeCapV15R0002SGPCat4K}
)
