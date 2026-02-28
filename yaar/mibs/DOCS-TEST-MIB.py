# SNMP MIB module (DOCS-TEST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-TEST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:28:39 2026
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

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

docsTestMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12)
)
if mibBuilder.loadTexts:
    docsTestMIB.setLastUpdated("0203150000Z")
if mibBuilder.loadTexts:
    docsTestMIB.setOrganization("DOCSIS 2.0 ATP Working Group")
if mibBuilder.loadTexts:
    docsTestMIB.setContactInfo(" David Raftus Postal: Terayon Canada Ltd 340 Terry Fox Drive, Suite 202 Ottawa Ontario Canada Phone: +1 613 592 1052 E-mail: david.raftus@terayon.com DOCSIS 2.0 ATP Working Group General Discussion: docsis-20@cablelabs.com, docsis-20-atp@cablelabs.com")
if mibBuilder.loadTexts:
    docsTestMIB.setDescription("This is the MIB Module supporting programmable test features for DOCSIS 2.0 compliant Cable Modems (CM) and Cable Modem Termination Systems (CMTS).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CableLabs_ObjectIdentity = ObjectIdentity
cableLabs = _CableLabs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491)
)
_ClabFunction_ObjectIdentity = ObjectIdentity
clabFunction = _ClabFunction_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1)
)
_ClabFuncMib2_ObjectIdentity = ObjectIdentity
clabFuncMib2 = _ClabFuncMib2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1, 1)
)
_ClabFuncProprietary_ObjectIdentity = ObjectIdentity
clabFuncProprietary = _ClabFuncProprietary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1, 2)
)
_ClabProject_ObjectIdentity = ObjectIdentity
clabProject = _ClabProject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2)
)
_ClabProjDocsis_ObjectIdentity = ObjectIdentity
clabProjDocsis = _ClabProjDocsis_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1)
)
_DocsTestMibObjects_ObjectIdentity = ObjectIdentity
docsTestMibObjects = _DocsTestMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1)
)
_DocsTestBaseObjects_ObjectIdentity = ObjectIdentity
docsTestBaseObjects = _DocsTestBaseObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 1)
)
_DocsTestCapability_Type = OctetString
_DocsTestCapability_Object = MibScalar
docsTestCapability = _DocsTestCapability_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 1, 1),
    _DocsTestCapability_Type()
)
docsTestCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsTestCapability.setStatus("current")
if mibBuilder.loadTexts:
    docsTestCapability.setDescription("Indicates the ability of this device to support the programmable features identified by the TYPE field from the CM/CMTS TLV table in [17]. Each octet within this octet string represents eight tests. For example, the first octet represents tests one through eight (with the msb representing test one) as identified by the TYPE field.")
_DocsTestStatus_Type = OctetString
_DocsTestStatus_Object = MibScalar
docsTestStatus = _DocsTestStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 1, 2),
    _DocsTestStatus_Type()
)
docsTestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsTestStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsTestStatus.setDescription("Indicates the current operating status of tests initiated through the docsTestSetupObjects. The octet representation is identical to that used by docsTestCapability. A bit representation of one indicates that a test is currently active, while zero indicates the test is inactive or has completed.")
_DocsTestSetupObjects_ObjectIdentity = ObjectIdentity
docsTestSetupObjects = _DocsTestSetupObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 2)
)


class _DocsTestType_Type(Integer32):
    """Custom type docsTestType based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_DocsTestType_Type.__name__ = "Integer32"
_DocsTestType_Object = MibScalar
docsTestType = _DocsTestType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 2, 1),
    _DocsTestType_Type()
)
docsTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsTestType.setStatus("current")
if mibBuilder.loadTexts:
    docsTestType.setDescription("Corresponds to the TYPE field from the CM/CMTS TLV Table in [17]. The default value of zero indicates no test has yet been initiated. A WrongValueError should be returned in response to a write request for a test not supported by the device. A read request will return the docsTestType value last successfully written, whether that test is active or inactive.")
_DocsTestData_Type = OctetString
_DocsTestData_Object = MibScalar
docsTestData = _DocsTestData_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 2, 2),
    _DocsTestData_Type()
)
docsTestData.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsTestData.setStatus("current")
if mibBuilder.loadTexts:
    docsTestData.setDescription("The OCTET STRING length and value correspond to the LENGTH and VALUE fields from the CM/CMTS TLV Table in [17]. A read request will return the docsTestData value last successfully written, whether that test is active or inactive.")
_DocsTestEnable_Type = TruthValue
_DocsTestEnable_Object = MibScalar
docsTestEnable = _DocsTestEnable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 1, 2, 3),
    _DocsTestEnable_Type()
)
docsTestEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsTestEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsTestEnable.setDescription("Used to initiate or stop the tests setup through the docsTestType and docsTestData objects. A CommitFailedError should be returned in response to a TRUE Write request if the values in docsTestType and docsTestData are incompatible, or a test could not be initiated for any other reason.")
_DocsTestConformance_ObjectIdentity = ObjectIdentity
docsTestConformance = _DocsTestConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 2)
)
_DocsTestCompliances_ObjectIdentity = ObjectIdentity
docsTestCompliances = _DocsTestCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 2, 1)
)
_DocsTestGroups_ObjectIdentity = ObjectIdentity
docsTestGroups = _DocsTestGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 2, 2)
)
_ClabProjPacketCable_ObjectIdentity = ObjectIdentity
clabProjPacketCable = _ClabProjPacketCable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2)
)
_ClabProjOpenCable_ObjectIdentity = ObjectIdentity
clabProjOpenCable = _ClabProjOpenCable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 3)
)
_ClabProjCableHome_ObjectIdentity = ObjectIdentity
clabProjCableHome = _ClabProjCableHome_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4)
)

# Managed Objects groups

docsTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 2, 2, 1)
)
docsTestGroup.setObjects(
      *(("DOCS-TEST-MIB", "docsTestCapability"),
        ("DOCS-TEST-MIB", "docsTestStatus"),
        ("DOCS-TEST-MIB", "docsTestType"),
        ("DOCS-TEST-MIB", "docsTestData"),
        ("DOCS-TEST-MIB", "docsTestEnable"))
)
if mibBuilder.loadTexts:
    docsTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsTestGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsTestBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12, 2, 1, 1)
)
docsTestBasicCompliance.setObjects(
    ("DOCS-TEST-MIB", "docsTestGroup")
)
if mibBuilder.loadTexts:
    docsTestBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsTestBasicCompliance.setDescription("The compliance statement for devices that implement the DOCSIS compliant programmable test features.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-TEST-MIB",
    **{"cableLabs": cableLabs,
       "clabFunction": clabFunction,
       "clabFuncMib2": clabFuncMib2,
       "clabFuncProprietary": clabFuncProprietary,
       "clabProject": clabProject,
       "clabProjDocsis": clabProjDocsis,
       "docsTestMIB": docsTestMIB,
       "docsTestMibObjects": docsTestMibObjects,
       "docsTestBaseObjects": docsTestBaseObjects,
       "docsTestCapability": docsTestCapability,
       "docsTestStatus": docsTestStatus,
       "docsTestSetupObjects": docsTestSetupObjects,
       "docsTestType": docsTestType,
       "docsTestData": docsTestData,
       "docsTestEnable": docsTestEnable,
       "docsTestConformance": docsTestConformance,
       "docsTestCompliances": docsTestCompliances,
       "docsTestBasicCompliance": docsTestBasicCompliance,
       "docsTestGroups": docsTestGroups,
       "docsTestGroup": docsTestGroup,
       "clabProjPacketCable": clabProjPacketCable,
       "clabProjOpenCable": clabProjOpenCable,
       "clabProjCableHome": clabProjCableHome}
)
