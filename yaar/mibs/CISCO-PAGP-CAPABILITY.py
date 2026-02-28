# SNMP MIB module (CISCO-PAGP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PAGP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:51 2026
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

ciscoPagpCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 391)
)
if mibBuilder.loadTexts:
    ciscoPagpCapability.setRevisions(
        ("2011-09-27 00:00",
         "2010-11-17 00:00",
         "2010-05-06 00:00",
         "2004-03-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPagpCapability.setLastUpdated("201109270000Z")
if mibBuilder.loadTexts:
    ciscoPagpCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPagpCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com cs-etherchan@cisco.com")
if mibBuilder.loadTexts:
    ciscoPagpCapability.setDescription("The capabilities description of CISCO-PAGP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoPagpCapV12R0111bEXCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 1)
)
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0111bEXCat6k.setProductRelease("""\
Cisco IOS 12.1(11b)EX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0111bEXCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0111bEXCat6k.setDescription("CISCO-PAGP-MIB capabilities.")

ciscoPagpCapV12R0217aSXCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 2)
)
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0217aSXCat6k.setProductRelease("""\
Cisco IOS 12.2(17a)SX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0217aSXCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0217aSXCat6k.setDescription("CISCO-PAGP-MIB capabilities.")

ciscoPagpCapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 3)
)
if mibBuilder.loadTexts:
    ciscoPagpCapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoPagpCapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapCatOSV08R0101.setDescription("CISCO-PAGP-MIB capabilities.")

ciscoPagpCapV12R0254SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 4)
)
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0254SGPCat4K.setProductRelease("Cisco IOS 12.2(54)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0254SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0254SGPCat4K.setDescription("CISCO-PAGP-MIB capabilities.")

ciscoPagpCapV12R0250SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 5)
)
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0250SYPCat6K.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0250SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapV12R0250SYPCat6K.setDescription("CISCO-PAGP-MIB capabilities.")

ciscoPagpCapV15R0001SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 391, 6)
)
if mibBuilder.loadTexts:
    ciscoPagpCapV15R0001SYPCat6k.setProductRelease("""\
Cisco IOS 15.0(1)SY on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoPagpCapV15R0001SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpCapV15R0001SYPCat6k.setDescription("CISCO-PAGP-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PAGP-CAPABILITY",
    **{"ciscoPagpCapability": ciscoPagpCapability,
       "ciscoPagpCapV12R0111bEXCat6k": ciscoPagpCapV12R0111bEXCat6k,
       "ciscoPagpCapV12R0217aSXCat6k": ciscoPagpCapV12R0217aSXCat6k,
       "ciscoPagpCapCatOSV08R0101": ciscoPagpCapCatOSV08R0101,
       "ciscoPagpCapV12R0254SGPCat4K": ciscoPagpCapV12R0254SGPCat4K,
       "ciscoPagpCapV12R0250SYPCat6K": ciscoPagpCapV12R0250SYPCat6K,
       "ciscoPagpCapV15R0001SYPCat6k": ciscoPagpCapV15R0001SYPCat6k}
)
