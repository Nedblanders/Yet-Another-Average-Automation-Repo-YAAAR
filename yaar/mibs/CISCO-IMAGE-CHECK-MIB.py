# SNMP MIB module (CISCO-IMAGE-CHECK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMAGE-CHECK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:53 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoImageCheckMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990)
)
if mibBuilder.loadTexts:
    ciscoImageCheckMIB.setLastUpdated("200305150000Z")
if mibBuilder.loadTexts:
    ciscoImageCheckMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoImageCheckMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoImageCheckMIB.setDescription("Initial version of Image Check MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoImageCheckMIBObjects_ObjectIdentity = ObjectIdentity
ciscoImageCheckMIBObjects = _CiscoImageCheckMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1)
)
_CiscoImageCheck_ObjectIdentity = ObjectIdentity
ciscoImageCheck = _CiscoImageCheck_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1)
)
_CiscoImageCheckOpTable_Object = MibTable
ciscoImageCheckOpTable = _CiscoImageCheckOpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoImageCheckOpTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckOpTable.setDescription("A table of Image check operation entries. Each entry represents an Image check operation that has been initiated. ")
_CiscoImageCheckOpEntry_Object = MibTableRow
ciscoImageCheckOpEntry = _CiscoImageCheckOpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1, 1)
)
ciscoImageCheckOpEntry.setIndexNames(
    (0, "CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckSerialNum"),
)
if mibBuilder.loadTexts:
    ciscoImageCheckOpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckOpEntry.setDescription("An Image check operation entry. Each entry consists of an image name, current status of the check operation and a row status. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status object. It must also, create the associated instance of the image name. This image is checked for compatibility with the image already running on the active supervisor. Once the appropriate instances of all the mandatory objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the operation. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo. Once an operation has been activated, it cannot be stopped. Once the operation completes, the management station should retrieve the value of the status object and delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing. ")


class _CiscoImageCheckSerialNum_Type(Integer32):
    """Custom type ciscoImageCheckSerialNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoImageCheckSerialNum_Type.__name__ = "Integer32"
_CiscoImageCheckSerialNum_Object = MibTableColumn
ciscoImageCheckSerialNum = _CiscoImageCheckSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1, 1, 1),
    _CiscoImageCheckSerialNum_Type()
)
ciscoImageCheckSerialNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoImageCheckSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckSerialNum.setDescription("Object which specifies a unique entry in the table. A management station wishing to initiate a check operation should use a pseudo-random value for this object when creating or modifying an instance of a ciscoImageCheckOpEntry. ")


class _CiscoImageCheckImageName_Type(SnmpAdminString):
    """Custom type ciscoImageCheckImageName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoImageCheckImageName_Type.__name__ = "SnmpAdminString"
_CiscoImageCheckImageName_Object = MibTableColumn
ciscoImageCheckImageName = _CiscoImageCheckImageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1, 1, 2),
    _CiscoImageCheckImageName_Type()
)
ciscoImageCheckImageName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoImageCheckImageName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckImageName.setDescription("Image file name that needs the verification. If the Image name is NULL then it is assumed that the image check is to be done with the image on standby supervisor. ")


class _CiscoImageCheckStatus_Type(Integer32):
    """Custom type ciscoImageCheckStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("inProgress", 2),
          ("inCompatLoose", 3),
          ("inCompatStrict", 4),
          ("compatible", 5),
          ("noStandby", 6),
          ("pssErr", 7),
          ("extractFail", 8),
          ("fileParseErr", 9),
          ("getIncompatErr", 10))
    )


_CiscoImageCheckStatus_Type.__name__ = "Integer32"
_CiscoImageCheckStatus_Object = MibTableColumn
ciscoImageCheckStatus = _CiscoImageCheckStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1, 1, 3),
    _CiscoImageCheckStatus_Type()
)
ciscoImageCheckStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoImageCheckStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckStatus.setDescription("The current status of the image check operation. If the status is inCompatLoose(3) or inCompatStrict(4), one can look at the detail reasons of incompatibilities by looking at ciscoImgChkResultsTable described below. If the status is compatible, then there is no need to look at the ciscoImgChkResultsTable. If the status is noStandby(6), pssErr(7), extractFail(8), fileParseErr(9) or getIncompatErr(10), there is some internal error in even starting the check compatibility process, and hence the ciscoImgChkResultsTable should not be read for any details. inProgress(2) - Image check is in progress inCompatLoose(3) - Loose incompatibility inCompatStrict(4) - Strict incompatibility compatible(5) - images are compatible noStandby(6) - standby supervisor is absent pssErr(7) - internal error extractFail(8) - Could not extract image fileParseErr(9) - Could not parse image getIncompatErr(10) - internal error in determining incompatibilities. ")
_CiscoImageCheckEntryStatus_Type = RowStatus
_CiscoImageCheckEntryStatus_Object = MibTableColumn
ciscoImageCheckEntryStatus = _CiscoImageCheckEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 1, 1, 4),
    _CiscoImageCheckEntryStatus_Type()
)
ciscoImageCheckEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoImageCheckEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckEntryStatus.setDescription("The status of this table entry.")
_CiscoImgChkResultsTable_Object = MibTable
ciscoImgChkResultsTable = _CiscoImgChkResultsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoImgChkResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkResultsTable.setDescription("This table lists the features and capabilities that are incompatible for the request that was made corresponding to the instance of ciscoImgChkFeatureIndex in the ciscoImageCheckOpTable.")
_CiscoImgChkResultsEntry_Object = MibTableRow
ciscoImgChkResultsEntry = _CiscoImgChkResultsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1)
)
ciscoImgChkResultsEntry.setIndexNames(
    (0, "CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckSerialNum"),
    (0, "CISCO-IMAGE-CHECK-MIB", "ciscoImgChkFeatureIndex"),
    (0, "CISCO-IMAGE-CHECK-MIB", "ciscoImgChkCapabIndex"),
)
if mibBuilder.loadTexts:
    ciscoImgChkResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkResultsEntry.setDescription("An entry of ciscoImgChkResultsTable. ")


class _CiscoImgChkFeatureIndex_Type(Integer32):
    """Custom type ciscoImgChkFeatureIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiscoImgChkFeatureIndex_Type.__name__ = "Integer32"
_CiscoImgChkFeatureIndex_Object = MibTableColumn
ciscoImgChkFeatureIndex = _CiscoImgChkFeatureIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 1),
    _CiscoImgChkFeatureIndex_Type()
)
ciscoImgChkFeatureIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoImgChkFeatureIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkFeatureIndex.setDescription("The index of the incompatible feature.")


class _CiscoImgChkCapabIndex_Type(Integer32):
    """Custom type ciscoImgChkCapabIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiscoImgChkCapabIndex_Type.__name__ = "Integer32"
_CiscoImgChkCapabIndex_Object = MibTableColumn
ciscoImgChkCapabIndex = _CiscoImgChkCapabIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 2),
    _CiscoImgChkCapabIndex_Type()
)
ciscoImgChkCapabIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoImgChkCapabIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkCapabIndex.setDescription("The index of the incompatible capability.")


class _CiscoImgChkFeatureName_Type(SnmpAdminString):
    """Custom type ciscoImgChkFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CiscoImgChkFeatureName_Type.__name__ = "SnmpAdminString"
_CiscoImgChkFeatureName_Object = MibTableColumn
ciscoImgChkFeatureName = _CiscoImgChkFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 3),
    _CiscoImgChkFeatureName_Type()
)
ciscoImgChkFeatureName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoImgChkFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkFeatureName.setDescription("The name of the incompatible feature. The list of features is subject to implementation in a given software release. The current list of features is as follows - fspf - FSPF Routing Protocol Application fcmpls - Multi-Protocol Label Switching fib - FIB Manager flogi - F Port Server rscn - RSCN Module fcns - Name Server fcdomain - Domain Manager fc-tunnel - FC MPLS tunnel ipfc - Ipfc Manager ipconf - IP Configuration Manager ips - IPS Manager port - Port Manager port-channel - Port Channel Manager span - Switch Port Analyzer sysmgr-ver - System Manager version controller vrrp-cfg - VRRP Configuration vsan - VSAN manager zone - Zone Server ")


class _CiscoImgChkCapabilityName_Type(SnmpAdminString):
    """Custom type ciscoImgChkCapabilityName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CiscoImgChkCapabilityName_Type.__name__ = "SnmpAdminString"
_CiscoImgChkCapabilityName_Object = MibTableColumn
ciscoImgChkCapabilityName = _CiscoImgChkCapabilityName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 4),
    _CiscoImgChkCapabilityName_Type()
)
ciscoImgChkCapabilityName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoImgChkCapabilityName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkCapabilityName.setDescription("The name of the incompatible capability. The list of capabilities is subject to implementation in a given software release. The current list of capabilities is as follows - CAP_FEATURE_SPAN_FCFWD_STBY_POP_ENABLED CAP_FEATURE_SPAN_IF_VSAN_SRC_MIX_NOT_ALLOWED CAP_FEATURE_SPAN_IF_SRC_VSAN_FILTER_NOT_ALLOWED CAP_FEATURE_SPAN_FC_TUNNEL_CFG CAP_FEATURE_SPAN_ST_PORT_CFG CAP_FEATURE_SPAN_FCIP_SRC_CFG CAP_FEATURE_SPAN_ISCSI_SRC_CFG CAP_FEATURE_ZS_READ_ONLY_ZONING CAP_FEATURE_ZS_LUN_ZONING CAP_FEATURE_PORT_MODE_ST_CFG CAP_FEATURE_FC_TUNNEL_CFG CAP_FEATURE_PORT_PERFORMANCE_BUF ")


class _CiscoImgChkCapabilityReq_Type(Integer32):
    """Custom type ciscoImgChkCapabilityReq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("strict", 1),
          ("loose", 2))
    )


_CiscoImgChkCapabilityReq_Type.__name__ = "Integer32"
_CiscoImgChkCapabilityReq_Object = MibTableColumn
ciscoImgChkCapabilityReq = _CiscoImgChkCapabilityReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 5),
    _CiscoImgChkCapabilityReq_Type()
)
ciscoImgChkCapabilityReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoImgChkCapabilityReq.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkCapabilityReq.setDescription("Whether capability check is strict or loose. ")


class _CiscoImgChkInCompDescr_Type(SnmpAdminString):
    """Custom type ciscoImgChkInCompDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoImgChkInCompDescr_Type.__name__ = "SnmpAdminString"
_CiscoImgChkInCompDescr_Object = MibTableColumn
ciscoImgChkInCompDescr = _CiscoImgChkInCompDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 1, 1, 2, 1, 6),
    _CiscoImgChkInCompDescr_Type()
)
ciscoImgChkInCompDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoImgChkInCompDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkInCompDescr.setDescription("Description of the incompatibilty. For example, if the name of the incompatibilty (the instance of ciscoImgChkCapabilityName) is CAP_FEATURE_ZS_READ_ONLY_ZONING, then the description will be - 'Zone Server - Read-only zoning configured'. For each incompatibility name that appears in ciscoImgChkCapabilityName, there will be a corresponding description described by the instance of this object. ")
_CiscoImageCheckMIBConformance_ObjectIdentity = ObjectIdentity
ciscoImageCheckMIBConformance = _CiscoImageCheckMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2)
)
_CiscoImageCheckMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoImageCheckMIBCompliances = _CiscoImageCheckMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2, 1)
)
_CiscoImageCheckMIBGroups_ObjectIdentity = ObjectIdentity
ciscoImageCheckMIBGroups = _CiscoImageCheckMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2, 2)
)

# Managed Objects groups

ciscoImageCheckOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2, 2, 1)
)
ciscoImageCheckOpGroup.setObjects(
      *(("CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckImageName"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckStatus"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoImageCheckOpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImageCheckOpGroup.setDescription("A collection of objects for Image Check Operations group.")

ciscoImgChkResultsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2, 2, 2)
)
ciscoImgChkResultsGroup.setObjects(
      *(("CISCO-IMAGE-CHECK-MIB", "ciscoImgChkFeatureName"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImgChkCapabilityName"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImgChkCapabilityReq"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImgChkInCompDescr"))
)
if mibBuilder.loadTexts:
    ciscoImgChkResultsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImgChkResultsGroup.setDescription("A collection of objects for Image check results group.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoImageCheckMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 99990, 2, 1, 1)
)
ciscoImageCheckMIBCompliance.setObjects(
      *(("CISCO-IMAGE-CHECK-MIB", "ciscoImageCheckOpGroup"),
        ("CISCO-IMAGE-CHECK-MIB", "ciscoImgChkResultsGroup"))
)
if mibBuilder.loadTexts:
    ciscoImageCheckMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageCheckMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-IMAGE-CHECK-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMAGE-CHECK-MIB",
    **{"ciscoImageCheckMIB": ciscoImageCheckMIB,
       "ciscoImageCheckMIBObjects": ciscoImageCheckMIBObjects,
       "ciscoImageCheck": ciscoImageCheck,
       "ciscoImageCheckOpTable": ciscoImageCheckOpTable,
       "ciscoImageCheckOpEntry": ciscoImageCheckOpEntry,
       "ciscoImageCheckSerialNum": ciscoImageCheckSerialNum,
       "ciscoImageCheckImageName": ciscoImageCheckImageName,
       "ciscoImageCheckStatus": ciscoImageCheckStatus,
       "ciscoImageCheckEntryStatus": ciscoImageCheckEntryStatus,
       "ciscoImgChkResultsTable": ciscoImgChkResultsTable,
       "ciscoImgChkResultsEntry": ciscoImgChkResultsEntry,
       "ciscoImgChkFeatureIndex": ciscoImgChkFeatureIndex,
       "ciscoImgChkCapabIndex": ciscoImgChkCapabIndex,
       "ciscoImgChkFeatureName": ciscoImgChkFeatureName,
       "ciscoImgChkCapabilityName": ciscoImgChkCapabilityName,
       "ciscoImgChkCapabilityReq": ciscoImgChkCapabilityReq,
       "ciscoImgChkInCompDescr": ciscoImgChkInCompDescr,
       "ciscoImageCheckMIBConformance": ciscoImageCheckMIBConformance,
       "ciscoImageCheckMIBCompliances": ciscoImageCheckMIBCompliances,
       "ciscoImageCheckMIBCompliance": ciscoImageCheckMIBCompliance,
       "ciscoImageCheckMIBGroups": ciscoImageCheckMIBGroups,
       "ciscoImageCheckOpGroup": ciscoImageCheckOpGroup,
       "ciscoImgChkResultsGroup": ciscoImgChkResultsGroup}
)
