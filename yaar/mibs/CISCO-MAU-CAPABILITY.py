# SNMP MIB module (CISCO-MAU-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAU-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:04 2026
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

ciscoMauCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 411)
)
if mibBuilder.loadTexts:
    ciscoMauCapability.setRevisions(
        ("2014-07-30 00:00",
         "2011-09-28 00:00",
         "2008-10-28 00:00",
         "2007-07-13 00:00",
         "2004-10-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMauCapability.setLastUpdated("201407300000Z")
if mibBuilder.loadTexts:
    ciscoMauCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMauCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMauCapability.setDescription("The capabilities description of MAU-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoMauCapCatOSV08R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 1)
)
if mibBuilder.loadTexts:
    ciscoMauCapCatOSV08R0401.setProductRelease("Cisco CatOS 8.4(1).")
if mibBuilder.loadTexts:
    ciscoMauCapCatOSV08R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapCatOSV08R0401.setDescription("MAU-MIB capabilities.")

ciscoMauCapV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 2)
)
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXHPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXHPCat6K.setDescription("MAU-MIB capabilities.")

ciscoMauCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 3)
)
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXIPCat6K.setDescription("MAU-MIB capabilities.")

ciscoMauCapV12R0233SXJPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 4)
)
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXJPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXJ on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXJPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapV12R0233SXJPCat6K.setDescription("MAU-MIB capabilities.")

ciscoMauCapV15R0001SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 5)
)
if mibBuilder.loadTexts:
    ciscoMauCapV15R0001SYPCat6K.setProductRelease("""\
Cisco IOS 15.0(1)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoMauCapV15R0001SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapV15R0001SYPCat6K.setDescription("MAU-MIB capabilities.")

ciscoMauCapV05R0003U0401PN3K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 411, 6)
)
if mibBuilder.loadTexts:
    ciscoMauCapV05R0003U0401PN3K.setProductRelease("""\
Cisco NX-OS 5.0(3)U4(1) on Nexus 3000 series
                     devices.""")
if mibBuilder.loadTexts:
    ciscoMauCapV05R0003U0401PN3K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMauCapV05R0003U0401PN3K.setDescription("MAU-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAU-CAPABILITY",
    **{"ciscoMauCapability": ciscoMauCapability,
       "ciscoMauCapCatOSV08R0401": ciscoMauCapCatOSV08R0401,
       "ciscoMauCapV12R0233SXHPCat6K": ciscoMauCapV12R0233SXHPCat6K,
       "ciscoMauCapV12R0233SXIPCat6K": ciscoMauCapV12R0233SXIPCat6K,
       "ciscoMauCapV12R0233SXJPCat6K": ciscoMauCapV12R0233SXJPCat6K,
       "ciscoMauCapV15R0001SYPCat6K": ciscoMauCapV15R0001SYPCat6K,
       "ciscoMauCapV05R0003U0401PN3K": ciscoMauCapV05R0003U0401PN3K}
)
