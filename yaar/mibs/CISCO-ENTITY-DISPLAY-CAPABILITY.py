# SNMP MIB module (CISCO-ENTITY-DISPLAY-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-DISPLAY-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:15 2026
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

ciscoEntityDisplayCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 379)
)
if mibBuilder.loadTexts:
    ciscoEntityDisplayCapability.setRevisions(
        ("2010-11-09 00:00",
         "2007-07-16 00:00",
         "2004-03-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityDisplayCapability.setLastUpdated("201011090000Z")
if mibBuilder.loadTexts:
    ciscoEntityDisplayCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityDisplayCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-displaymib@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityDisplayCapability.setDescription("The capabilities description of CISCO-ENTITY-DISPLAY-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cEntDisplayCapCatOSV08R0301Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 379, 1)
)
if mibBuilder.loadTexts:
    cEntDisplayCapCatOSV08R0301Cat6k.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                          and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cEntDisplayCapCatOSV08R0301Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntDisplayCapCatOSV08R0301Cat6k.setDescription("CISCO-ENTITY-DISPLAY-MIB capabilities.")

cEntDisplayCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 379, 2)
)
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0233SXHPCat6k.setDescription("CISCO-ENTITY-DISPLAY-MIB capabilities.")

cEntDisplayCapV12R0250SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 379, 3)
)
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0250SYPCat6k.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0250SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEntDisplayCapV12R0250SYPCat6k.setDescription("CISCO-ENTITY-DISPLAY-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-DISPLAY-CAPABILITY",
    **{"ciscoEntityDisplayCapability": ciscoEntityDisplayCapability,
       "cEntDisplayCapCatOSV08R0301Cat6k": cEntDisplayCapCatOSV08R0301Cat6k,
       "cEntDisplayCapV12R0233SXHPCat6k": cEntDisplayCapV12R0233SXHPCat6k,
       "cEntDisplayCapV12R0250SYPCat6k": cEntDisplayCapV12R0250SYPCat6k}
)
