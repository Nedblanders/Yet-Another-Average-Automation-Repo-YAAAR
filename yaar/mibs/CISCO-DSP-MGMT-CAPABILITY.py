# SNMP MIB module (CISCO-DSP-MGMT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DSP-MGMT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:48 2026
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

ciscoDspMgmtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 121)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapability.setRevisions(
        ("2011-04-18 00:00",
         "2006-08-09 00:00",
         "2005-10-16 00:00",
         "2005-06-29 00:00",
         "2005-04-21 00:00",
         "2004-08-07 00:00",
         "2003-09-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapability.setLastUpdated("201104180000Z")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapability.setDescription("The agent capabilities for CISCO-DSP-MGMT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoDspMgmtCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 1)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R00.setDescription("Agent capabilities for Voice Switch Service Module(VXSM) in Release 5.0.0.")

ciscoDspMgmtCapabilityV5R015 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 2)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R015.setProductRelease("MGX8850 Release 5.0.15")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R015.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R015.setDescription("Agent capabilities for Voice Switch Service Module(VXSM) in Release 5.0.15")

ciscoDspMgmtCapabilityV5R100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 3)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R100.setProductRelease("MGX8880 Release 5.1.00")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R100.setDescription("Agent capabilities for Voice Switch Service Module(VXSM) in Release 5.1.00")

ciscoDspMgmtCapabilityV12R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 4)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV12R03.setProductRelease("Cisco IOS 12.3")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV12R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV12R03.setDescription("Cisco DSP Management MIB capabilities")

ciscoDspMgmtCapabilityV5R300 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 5)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R300.setProductRelease("MGX8880 Release 5.3.00")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R300.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R300.setDescription("Agent capabilities for Voice Switch Service Module(VXSM) in Release 5.3.00")

ciscoDspMgmtCapabilityV5R400 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 6)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R400.setProductRelease("MGX8880 Release 5.4.00")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R400.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV5R400.setDescription("Agent capabilities for Voice Switch Service Module(VXSM) in Release 5.4.00")

ciscoDspMgmtCapabilityV15R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 121, 7)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV15R02.setProductRelease("""\
OS=IOS
                     OSVERSION=15.2(1)T
                     PLATFORM=c29xx,c3925,c3945,c3925E,c3945E
                     INTERFACE=None""")
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV15R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtCapabilityV15R02.setDescription("Cisco DSP Management MIB capabilities for IOS.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DSP-MGMT-CAPABILITY",
    **{"ciscoDspMgmtCapability": ciscoDspMgmtCapability,
       "ciscoDspMgmtCapabilityV5R00": ciscoDspMgmtCapabilityV5R00,
       "ciscoDspMgmtCapabilityV5R015": ciscoDspMgmtCapabilityV5R015,
       "ciscoDspMgmtCapabilityV5R100": ciscoDspMgmtCapabilityV5R100,
       "ciscoDspMgmtCapabilityV12R03": ciscoDspMgmtCapabilityV12R03,
       "ciscoDspMgmtCapabilityV5R300": ciscoDspMgmtCapabilityV5R300,
       "ciscoDspMgmtCapabilityV5R400": ciscoDspMgmtCapabilityV5R400,
       "ciscoDspMgmtCapabilityV15R02": ciscoDspMgmtCapabilityV15R02}
)
