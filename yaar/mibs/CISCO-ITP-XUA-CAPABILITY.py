# SNMP MIB module (CISCO-ITP-XUA-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-XUA-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:03 2026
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

ciscoItpXuaCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 268)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapability.setRevisions(
        ("2008-06-25 00:00",
         "2007-09-26 00:00",
         "2006-10-05 00:00",
         "2004-11-03 00:00",
         "2003-10-15 00:00",
         "2003-08-15 00:00",
         "2002-05-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapability.setLastUpdated("200806250000Z")
if mibBuilder.loadTexts:
    ciscoItpXuaCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpXuaCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpXuaCapability.setDescription("Agent capabilities for the CISCO-ITP-XUA-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoItpXuaCapabilityV12R0204MB5 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 1)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0204MB5.setProductRelease("Cisco IOS 12.2(4)MB5")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0204MB5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0204MB5.setDescription("IOS 12.2(4)MB5 Cisco CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0219SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 2)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0219SW.setProductRelease("Cisco IOS 12.2(19)SW")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0219SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0219SW.setDescription("IOS 12.2(19)SW Cisco CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0223SW01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 3)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0223SW01.setProductRelease("Cisco IOS 12.2(23)SW01")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0223SW01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0223SW01.setDescription("IOS 12.2(23)SW01 Cisco CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0225SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 4)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0225SW.setProductRelease("Cisco IOS 12.2(25)SW")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0225SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0225SW.setDescription("IOS 12.2(25)SW Cisco CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0218IXA = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 5)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXA.setProductRelease("Cisco IOS 12.2(18)IXA")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXA.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXA.setDescription("IOS 12.2(18)IXA Cisco CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0411SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 6)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0411SW.setProductRelease("Cisco IOS 12.4(11)SW")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0411SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0411SW.setDescription("Cisco IOS 12.4(11)SW CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0415SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 7)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0415SW.setProductRelease("Cisco IOS 12.4(15)SW")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0415SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0415SW.setDescription("Cisco IOS 12.4(15)SW CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0218IXE = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 8)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXE.setProductRelease("Cisco IOS 12.2(18)IXE")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXE.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0218IXE.setDescription("Cisco IOS 12.2(18)IXE CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")

ciscoItpXuaCapabilityV12R0233IRA = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 268, 9)
)
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0233IRA.setProductRelease("Cisco IOS 12.2(33)IRA")
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0233IRA.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpXuaCapabilityV12R0233IRA.setDescription("Cisco IOS 12.2(33)IRA CISCO-ITP-XUA-MIB.my User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-XUA-CAPABILITY",
    **{"ciscoItpXuaCapability": ciscoItpXuaCapability,
       "ciscoItpXuaCapabilityV12R0204MB5": ciscoItpXuaCapabilityV12R0204MB5,
       "ciscoItpXuaCapabilityV12R0219SW": ciscoItpXuaCapabilityV12R0219SW,
       "ciscoItpXuaCapabilityV12R0223SW01": ciscoItpXuaCapabilityV12R0223SW01,
       "ciscoItpXuaCapabilityV12R0225SW": ciscoItpXuaCapabilityV12R0225SW,
       "ciscoItpXuaCapabilityV12R0218IXA": ciscoItpXuaCapabilityV12R0218IXA,
       "ciscoItpXuaCapabilityV12R0411SW": ciscoItpXuaCapabilityV12R0411SW,
       "ciscoItpXuaCapabilityV12R0415SW": ciscoItpXuaCapabilityV12R0415SW,
       "ciscoItpXuaCapabilityV12R0218IXE": ciscoItpXuaCapabilityV12R0218IXE,
       "ciscoItpXuaCapabilityV12R0233IRA": ciscoItpXuaCapabilityV12R0233IRA}
)
