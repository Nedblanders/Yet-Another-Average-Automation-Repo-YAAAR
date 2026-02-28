# SNMP MIB module (CISCO-UDLDP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UDLDP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:40 2026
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

ciscoUdldpCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 344)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapability.setRevisions(
        ("2012-09-10 00:00",
         "2011-03-30 00:00",
         "2010-03-16 09:00",
         "2004-04-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapability.setLastUpdated("201209100000Z")
if mibBuilder.loadTexts:
    ciscoUdldpCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUdldpCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoUdldpCapability.setDescription("The capabilities description of CISCO-UDLDP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoUdldpCapV12R0214SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 1)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0214SXCat6K.setProductRelease("""\
Cisco IOS 12.2(14SX) on Catalyst 6000/6500
                    and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0214SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0214SXCat6K.setDescription("CISCO-UDLDP-MIB capabilities.")

ciscoUdldpCapCatOSV07R0604 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 2)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV07R0604.setProductRelease("Cisco CatOS 7.6(4).")
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV07R0604.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV07R0604.setDescription("CISCO-UDLDP-MIB capabilities.")

ciscoUdldpCapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 3)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapCatOSV08R0101.setDescription("CISCO-UDLDP-MIB capabilities.")

ciscoUdldpCapV12R0233SXI4PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 4)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0233SXI4PCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI4 on Catalyst 6000/6500
                    series devices running IOS images.""")
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0233SXI4PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapV12R0233SXI4PCat6K.setDescription("CISCO-UDLDP-MIB capabilities.")

ciscoUdldpCapV15R0002SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 5)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0002SGPCat4K.setProductRelease("""\
Cisco IOS 15.0(2)SG on Catalyst 4000 family
                    switches.""")
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0002SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0002SGPCat4K.setDescription("CISCO-UDLDP-MIB capabilities.")

ciscoUdldpCapV15R0001SY1PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 344, 6)
)
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0001SY1PCat6K.setProductRelease("""\
Cisco IOS 15.0(1)SY1 on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0001SY1PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUdldpCapV15R0001SY1PCat6K.setDescription("CISCO-UDLDP-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UDLDP-CAPABILITY",
    **{"ciscoUdldpCapability": ciscoUdldpCapability,
       "ciscoUdldpCapV12R0214SXCat6K": ciscoUdldpCapV12R0214SXCat6K,
       "ciscoUdldpCapCatOSV07R0604": ciscoUdldpCapCatOSV07R0604,
       "ciscoUdldpCapCatOSV08R0101": ciscoUdldpCapCatOSV08R0101,
       "ciscoUdldpCapV12R0233SXI4PCat6K": ciscoUdldpCapV12R0233SXI4PCat6K,
       "ciscoUdldpCapV15R0002SGPCat4K": ciscoUdldpCapV15R0002SGPCat4K,
       "ciscoUdldpCapV15R0001SY1PCat6K": ciscoUdldpCapV15R0001SY1PCat6K}
)
