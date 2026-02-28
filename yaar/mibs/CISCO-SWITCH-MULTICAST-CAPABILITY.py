# SNMP MIB module (CISCO-SWITCH-MULTICAST-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-MULTICAST-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:08 2026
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

(InetAddressType,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressType")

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

ciscoSwitchMulticastCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 546)
)
if mibBuilder.loadTexts:
    ciscoSwitchMulticastCapability.setRevisions(
        ("2010-11-11 00:00",
         "2008-10-30 00:00",
         "2007-07-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchMulticastCapability.setLastUpdated("201011110000Z")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchMulticastCapability.setDescription("The capabilities description of CISCO-SWITCH-MULTICAST-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cswmCapabilityV12R0219SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 546, 1)
)
if mibBuilder.loadTexts:
    cswmCapabilityV12R0219SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    cswmCapabilityV12R0219SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswmCapabilityV12R0219SXHPCat6k.setDescription("CISCO-SWITCH-MULTICAST-MIB capabilities.")

cswmCapabilityV12R0233SXIPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 546, 2)
)
if mibBuilder.loadTexts:
    cswmCapabilityV12R0233SXIPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    cswmCapabilityV12R0233SXIPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswmCapabilityV12R0233SXIPCat6k.setDescription("CISCO-SWITCH-MULTICAST-MIB capabilities.")

cswmCapabilityV12R0250SYPCat6kPfc4 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 546, 3)
)
if mibBuilder.loadTexts:
    cswmCapabilityV12R0250SYPCat6kPfc4.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                         series devices with PFC4 card.""")
if mibBuilder.loadTexts:
    cswmCapabilityV12R0250SYPCat6kPfc4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswmCapabilityV12R0250SYPCat6kPfc4.setDescription("CISCO-SWITCH-MULTICAST-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-MULTICAST-CAPABILITY",
    **{"ciscoSwitchMulticastCapability": ciscoSwitchMulticastCapability,
       "cswmCapabilityV12R0219SXHPCat6k": cswmCapabilityV12R0219SXHPCat6k,
       "cswmCapabilityV12R0233SXIPCat6k": cswmCapabilityV12R0233SXIPCat6k,
       "cswmCapabilityV12R0250SYPCat6kPfc4": cswmCapabilityV12R0250SYPCat6kPfc4}
)
