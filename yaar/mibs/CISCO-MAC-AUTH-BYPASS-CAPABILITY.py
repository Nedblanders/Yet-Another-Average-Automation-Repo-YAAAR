# SNMP MIB module (CISCO-MAC-AUTH-BYPASS-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAC-AUTH-BYPASS-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:48:47 2026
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

ciscoMacAuthBypassCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 574)
)
if mibBuilder.loadTexts:
    ciscoMacAuthBypassCapability.setRevisions(
        ("2010-03-09 00:00",
         "2008-10-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMacAuthBypassCapability.setLastUpdated("201003090000Z")
if mibBuilder.loadTexts:
    ciscoMacAuthBypassCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMacAuthBypassCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ibns@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMacAuthBypassCapability.setDescription("The capabilities description of CISCO-MAC-AUTH-BYPASS-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoMabCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 574, 1)
)
if mibBuilder.loadTexts:
    ciscoMabCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoMabCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMabCapV12R0233SXIPCat6K.setDescription("CISCO-MAC-AUTH-BYPASS-MIB capabilities.")

ciscoMabCapV12R0252SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 574, 2)
)
if mibBuilder.loadTexts:
    ciscoMabCapV12R0252SGPCat4K.setProductRelease("Cisco IOS 12.2(52)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    ciscoMabCapV12R0252SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMabCapV12R0252SGPCat4K.setDescription("CISCO-MAC-AUTH-BYPASS-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAC-AUTH-BYPASS-CAPABILITY",
    **{"ciscoMacAuthBypassCapability": ciscoMacAuthBypassCapability,
       "ciscoMabCapV12R0233SXIPCat6K": ciscoMabCapV12R0233SXIPCat6K,
       "ciscoMabCapV12R0252SGPCat4K": ciscoMabCapV12R0252SGPCat4K}
)
