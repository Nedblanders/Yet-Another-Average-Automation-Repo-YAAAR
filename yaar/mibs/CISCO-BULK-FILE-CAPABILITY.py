# SNMP MIB module (CISCO-BULK-FILE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BULK-FILE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:26 2026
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

ciscoBulkFileCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 188)
)
if mibBuilder.loadTexts:
    ciscoBulkFileCapability.setRevisions(
        ("2006-02-06 00:00",
         "2003-11-13 00:00",
         "2002-02-17 00:00",
         "2000-12-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBulkFileCapability.setLastUpdated("200602060000Z")
if mibBuilder.loadTexts:
    ciscoBulkFileCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBulkFileCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBulkFileCapability.setDescription("Agent capabilities for CISCO-BULK-FILE-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoBulkFileCapabilityV1R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 188, 1)
)
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV1R0.setProductRelease("Cisco IOS mc 1.0")
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV1R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV1R0.setDescription("Cisco Bulk File MIB capabilities")

ciscoBulkFileCapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 188, 2)
)
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV2R00.setProductRelease("""\
MGX8850 Release 2.00,
                          BPX SES Release 1.00.""")
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV2R00.setDescription("CISCO-BULK-FILE-MIB Capabilities.")

ciscoBulkFileCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 188, 3)
)
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV3R00.setProductRelease("""\
MGX8850 Release 3.00,
                          BPX SES Release 3.00,
                          VXSM  Release 5.0.0.""")
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileCapabilityV3R00.setDescription("CISCO-BULK-FILE-MIB Capabilities.")

ciscoBulkFileCapCRS1V2R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 188, 4)
)
if mibBuilder.loadTexts:
    ciscoBulkFileCapCRS1V2R0.setProductRelease("Cisco IOS XR 2.0 for CRS-1")
if mibBuilder.loadTexts:
    ciscoBulkFileCapCRS1V2R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileCapCRS1V2R0.setDescription("CISCO-BULK-FILE-MIB Capabilities for IOS XR release 2.0")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BULK-FILE-CAPABILITY",
    **{"ciscoBulkFileCapability": ciscoBulkFileCapability,
       "ciscoBulkFileCapabilityV1R0": ciscoBulkFileCapabilityV1R0,
       "ciscoBulkFileCapabilityV2R00": ciscoBulkFileCapabilityV2R00,
       "ciscoBulkFileCapabilityV3R00": ciscoBulkFileCapabilityV3R00,
       "ciscoBulkFileCapCRS1V2R0": ciscoBulkFileCapCRS1V2R0}
)
