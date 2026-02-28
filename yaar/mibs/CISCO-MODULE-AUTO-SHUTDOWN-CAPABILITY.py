# SNMP MIB module (CISCO-MODULE-AUTO-SHUTDOWN-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MODULE-AUTO-SHUTDOWN-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:42 2026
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

cmAutoShutdownCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 386)
)
if mibBuilder.loadTexts:
    cmAutoShutdownCapability.setRevisions(
        ("2008-10-29 00:00",
         "2004-01-19 00:00")
    )
if mibBuilder.loadTexts:
    cmAutoShutdownCapability.setLastUpdated("200810290000Z")
if mibBuilder.loadTexts:
    cmAutoShutdownCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cmAutoShutdownCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    cmAutoShutdownCapability.setDescription("The capabilities description of CISCO-MODULE-AUTO-SHUTDOWN-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cmAutoShutdownCapCatOSV08R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 386, 1)
)
if mibBuilder.loadTexts:
    cmAutoShutdownCapCatOSV08R0301.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                    and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cmAutoShutdownCapCatOSV08R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmAutoShutdownCapCatOSV08R0301.setDescription("CISCO-MODULE-AUTO-SHUTDOWN-MIB capabilities.")

cmAutoShutdownCapV12R0233SXH3PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 386, 2)
)
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXH3PCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH3 on Catalyst 6000/6500
                        series devices.""")
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXH3PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXH3PCat6K.setDescription("CISCO-MODULE-AUTO-SHUTDOWN-MIB capabilities.")

cmAutoShutdownCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 386, 3)
)
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                        series devices.""")
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmAutoShutdownCapV12R0233SXIPCat6K.setDescription("CISCO-MODULE-AUTO-SHUTDOWN-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MODULE-AUTO-SHUTDOWN-CAPABILITY",
    **{"cmAutoShutdownCapability": cmAutoShutdownCapability,
       "cmAutoShutdownCapCatOSV08R0301": cmAutoShutdownCapCatOSV08R0301,
       "cmAutoShutdownCapV12R0233SXH3PCat6K": cmAutoShutdownCapV12R0233SXH3PCat6K,
       "cmAutoShutdownCapV12R0233SXIPCat6K": cmAutoShutdownCapV12R0233SXIPCat6K}
)
