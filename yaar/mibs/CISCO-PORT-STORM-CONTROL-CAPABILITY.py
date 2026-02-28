# SNMP MIB module (CISCO-PORT-STORM-CONTROL-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PORT-STORM-CONTROL-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:14 2026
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

ciscoPortStormControlCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 542)
)
if mibBuilder.loadTexts:
    ciscoPortStormControlCapability.setRevisions(
        ("2014-04-04 00:00",
         "2012-09-07 00:00",
         "2011-03-24 00:00",
         "2007-07-03 00:00",
         "2007-07-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPortStormControlCapability.setLastUpdated("201404040000Z")
if mibBuilder.loadTexts:
    ciscoPortStormControlCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPortStormControlCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPortStormControlCapability.setDescription("Agent capabilities for CISCO-PORT-STORM-CONTROL-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cpscCapabilityV12R0240SGCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 542, 1)
)
if mibBuilder.loadTexts:
    cpscCapabilityV12R0240SGCat4K.setProductRelease("Cisco IOS 12.2(40)SG on Cat4K platform")
if mibBuilder.loadTexts:
    cpscCapabilityV12R0240SGCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscCapabilityV12R0240SGCat4K.setDescription("CISCO-PORT-STORM-CONTROL-MIB capabilities")

cpscCapabilityV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 542, 2)
)
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXHPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXHPCat6K.setDescription("CISCO-PORT-STORM-CONTROL-MIB capabilities.")

cpscCapabilityV12R0233SXJPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 542, 3)
)
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXJPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXJ on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXJPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscCapabilityV12R0233SXJPCat6k.setDescription("CISCO-PORT-STORM-CONTROL-MIB capabilities.")

cpscCapabilityV15R0101SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 542, 4)
)
if mibBuilder.loadTexts:
    cpscCapabilityV15R0101SYPCat6k.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cpscCapabilityV15R0101SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscCapabilityV15R0101SYPCat6k.setDescription("CISCO-PORT-STORM-CONTROL-MIB capabilities.")

cpscCapabilityV06R0002U0301PN3K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 542, 5)
)
if mibBuilder.loadTexts:
    cpscCapabilityV06R0002U0301PN3K.setProductRelease("Cisco NX-OS 6.0(2)U3(1) on Nexus 3000.")
if mibBuilder.loadTexts:
    cpscCapabilityV06R0002U0301PN3K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpscCapabilityV06R0002U0301PN3K.setDescription("CISCO-PORT-STORM-CONTROL-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PORT-STORM-CONTROL-CAPABILITY",
    **{"ciscoPortStormControlCapability": ciscoPortStormControlCapability,
       "cpscCapabilityV12R0240SGCat4K": cpscCapabilityV12R0240SGCat4K,
       "cpscCapabilityV12R0233SXHPCat6K": cpscCapabilityV12R0233SXHPCat6K,
       "cpscCapabilityV12R0233SXJPCat6k": cpscCapabilityV12R0233SXJPCat6k,
       "cpscCapabilityV15R0101SYPCat6k": cpscCapabilityV15R0101SYPCat6k,
       "cpscCapabilityV06R0002U0301PN3K": cpscCapabilityV06R0002U0301PN3K}
)
