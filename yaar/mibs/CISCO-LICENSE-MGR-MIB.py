# SNMP MIB module (CISCO-LICENSE-MGR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LICENSE-MGR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:44 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TestAndIncr,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TestAndIncr",
    "TruthValue")


# MODULE-IDENTITY

ciscoLicenseMgrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369)
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrMIB.setRevisions(
        ("2008-11-04 00:00",
         "2008-04-22 00:00",
         "2007-08-02 00:00",
         "2006-12-17 00:00",
         "2005-09-30 00:00",
         "2004-12-01 00:00",
         "2004-07-20 00:00",
         "2003-11-27 00:00",
         "2003-10-30 00:00",
         "2003-09-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrMIB.setLastUpdated("201904150000Z")
if mibBuilder.loadTexts:
    ciscoLicenseMgrMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLicenseMgrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoLicenseMgrMIB.setDescription("The MIB module for a method of managing license files on the system. Licensing mechanism provides more flexibility in supporting various features in the system. Feature License is the specification of the permission to use a particular feature, indicated through license file. The permissions can also specify the limit on the number of concurrent usages of the feature, the limit on time period of the feature usage and the device where the feature has to be used. License files will be given to customers when they buy the licenses. User should copy the license file to some location on the system, for installing.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ClmLicenseType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("portActivation", 1),
          ("portActivation10G", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention identifies the license type and the license that can be acquired on. portActivation(1) - License for port activation for ports with port speed 1/2/4G. This is per interface. portActivation10G(2) - License for port activation for ports with port speed 10G. This is per interface."


# MIB Managed Objects in the order of their OIDs

_CiscoLicenseMgrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrMIBObjects = _CiscoLicenseMgrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1)
)
_CiscoLicenseMgrConfig_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrConfig = _CiscoLicenseMgrConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 1)
)


class _ClmHostId_Type(SnmpAdminString):
    """Custom type clmHostId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(40, 40),
    )
    fixed_length = 40


_ClmHostId_Type.__name__ = "SnmpAdminString"
_ClmHostId_Object = MibScalar
clmHostId = _ClmHostId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 1, 1),
    _ClmHostId_Type()
)
clmHostId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmHostId.setStatus("current")
if mibBuilder.loadTexts:
    clmHostId.setDescription("This object contains the 'License hostid' of the local system. Its value is an opaque string, and is used to identify the local system when requesting license(s) for this system.")


class _ClmNotificationsEnable_Type(TruthValue):
    """Custom type clmNotificationsEnable based on TruthValue"""
    defaultValue = 1


_ClmNotificationsEnable_Type.__name__ = "TruthValue"
_ClmNotificationsEnable_Object = MibScalar
clmNotificationsEnable = _ClmNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 1, 2),
    _ClmNotificationsEnable_Type()
)
clmNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    clmNotificationsEnable.setDescription("This object indicates whether the system should generate notifications specified in 'clmNotificationGroup' or not.")
_ClmLicenseConfiguration_ObjectIdentity = ObjectIdentity
clmLicenseConfiguration = _ClmLicenseConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2)
)
_ClmLicenseConfigSpinLock_Type = TestAndIncr
_ClmLicenseConfigSpinLock_Object = MibScalar
clmLicenseConfigSpinLock = _ClmLicenseConfigSpinLock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 1),
    _ClmLicenseConfigSpinLock_Type()
)
clmLicenseConfigSpinLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseConfigSpinLock.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseConfigSpinLock.setDescription("This object is used to facilitate modification of clmLicenseFileURI, clmLicenseFileTargetName and clmLicenseConfigCommand objects by multiple managers. The procedure for modifying the above three objects are as follows: 1. Determine new values for clmLicenseFileURI, clmLicenseFileTargetName and clmLicenseConfigCommand. 2. Retrieve the value of clmLicenseConfigSpinLock. 3. Set the value of clmLicenseConfigSpinLock to the retrieved value, and (in the same PDU) the value of clmLicenseFileURI to the new value. If the set fails for the clmLicenseConfigSpinLock object, go back to step 2. 4. Set the value of clmLicenseConfigSpinLock to the retrieved value incremented by one, and (in the same PDU) the value of clmLicenseFileTargetName to its new value. If the set fails for clmLicenseConfigSpinLock, go back to step 2. 5. Set the value of clmLicenseConfigSpinLock to the retrieved value incremented by two, and (in the same PDU) the value of clmLicenseConfigCommand to 'install' or 'uninstall' or 'update'. If the set fails for clmLicenseConfigSpinLock, go back to step 2. Note that if it's possible to include clmLicenseFileTargetName and/or clmLicenseConfigCommand in the (Set Request) PDU of an earlier step, then step 4 and/or 5, can be eliminated.")


class _ClmLicenseFileURI_Type(SnmpAdminString):
    """Custom type clmLicenseFileURI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_ClmLicenseFileURI_Type.__name__ = "SnmpAdminString"
_ClmLicenseFileURI_Object = MibScalar
clmLicenseFileURI = _ClmLicenseFileURI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 2),
    _ClmLicenseFileURI_Type()
)
clmLicenseFileURI.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseFileURI.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileURI.setDescription("This object represents the location on the local system, from which the license file will be picked for installation or updating. User should have copied the license file provided by CISCO-CCO , by some other means ( for example, thru CLI) to this location. For example, the value of this object could be 'bootflash:licfile1.lic'. This object MUST be set to a valid value before or concurrently with setting the value of the clmLicenseConfigCommand object to 'install' or 'update'. For uninstall operation the value of this object is not considered, it is irrelevant.")


class _ClmLicenseFileTargetName_Type(SnmpAdminString):
    """Custom type clmLicenseFileTargetName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_ClmLicenseFileTargetName_Type.__name__ = "SnmpAdminString"
_ClmLicenseFileTargetName_Object = MibScalar
clmLicenseFileTargetName = _ClmLicenseFileTargetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 3),
    _ClmLicenseFileTargetName_Type()
)
clmLicenseFileTargetName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseFileTargetName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileTargetName.setDescription("This object represents the name with which the license file will be installed, or the name of the license file for uninstall, or the name of the license file to be updated. For 'uninstall' operation, this object must be set to the appropriate value, i.e., a non-zero length string, before or concurrently with setting the value of clmLicenseConfigCommand object to 'uninstall'. For 'install' operation, this object is set either to the file name with which the license will be installed, or to the zero-length string. In the latter case, the filename specified through clmLicenseFileURI will be used for installing the license. For example, if the value of clmLicenseFileURI object is set to 'bootflash:licfile1.lic' and this object is set to 'target1.lic', then the license will be installed with the filename 'target1.lic'. If this object contains zero length string then license will be installed with the filename 'licfile1.lic'. For 'update' operation, this object is set either to the file name which is to be updated (overwritten), or to the zero-length string. In the latter case, the filename specified through clmLicenseFileURI, will be updated. For example, if the value of clmLicenseFileURI object is set to 'bootflash:licfile2.lic' and this object is set to 'target2.lic', then the already installed license file 'target2.lic' will be updated by the contents of 'bootflash:licfile2.lic'. If this object contains zero length string then the already installed license file 'licfile2.lic' will be updated with the contents of 'bootflash:licfile2.lic'.")


class _ClmLicenseConfigCommand_Type(Integer32):
    """Custom type clmLicenseConfigCommand based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("install", 1),
          ("uninstall", 2),
          ("noOp", 3),
          ("update", 4))
    )


_ClmLicenseConfigCommand_Type.__name__ = "Integer32"
_ClmLicenseConfigCommand_Object = MibScalar
clmLicenseConfigCommand = _ClmLicenseConfigCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 4),
    _ClmLicenseConfigCommand_Type()
)
clmLicenseConfigCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseConfigCommand.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseConfigCommand.setDescription("The command to be executed. Command Remarks install Installs the license file specified thru the clmLicenseFileURI on the system, also performs some verification on the license file before installing. uninstall Uninstalls the license file specified in the clmLicenseFileTargetName object. noOp no operation will be performed. update Updates (Overwrites) an already installed license file. The value of this object when read is always 'noOp'.")


class _ClmLicenseConfigCommandStatus_Type(Integer32):
    """Custom type clmLicenseConfigCommandStatus based on Integer32"""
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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27)
        )
    )
    namedValues = NamedValues(
        *(("success", 1),
          ("inProgress", 2),
          ("corruptedLicenseFile", 3),
          ("targetLicenseFileAlreadyExist", 4),
          ("invalidLicenseFileName", 5),
          ("duplicateLicense", 6),
          ("licenseInUse", 7),
          ("generalLicensingFailure", 8),
          ("none", 9),
          ("licenseExpiryConflict", 10),
          ("invalidLicenseCount", 11),
          ("notThisHost", 12),
          ("licenseInGraceExceeded", 13),
          ("licenseFileNotFound", 14),
          ("licenseFileMissing", 15),
          ("invalidLicenseFileExtension", 16),
          ("invalidURI", 17),
          ("noDemoLicenseSupport", 18),
          ("invalidPlatform", 19),
          ("licenseServerBusy", 20),
          ("invalidLicenseFeature", 21),
          ("noFeatureSupport", 22),
          ("emptyLicenseFile", 23),
          ("invalidServerLine", 24),
          ("invalidVendorLine", 25),
          ("invalidLicFilenameSize", 26),
          ("permanentLicenseExpiryConflict", 27))
    )


_ClmLicenseConfigCommandStatus_Type.__name__ = "Integer32"
_ClmLicenseConfigCommandStatus_Object = MibScalar
clmLicenseConfigCommandStatus = _ClmLicenseConfigCommandStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 5),
    _ClmLicenseConfigCommandStatus_Type()
)
clmLicenseConfigCommandStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseConfigCommandStatus.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseConfigCommandStatus.setDescription("The status of the license install / uninstall / update operation. success (1) - install/uninstall/update operation completed successfully. inProgress (2) - License install/uninstall/update operation is in progress. corruptedLicenseFile (3) - License file content is Invalid/Corrupted. targetLicenseFileAlreadyExist (4) - Target license file name already exist. invalidLicenseFileName (5) - Invalid license file target name for install / uninstall operation. duplicateLicense (6) - License file is already installed. licenseInUse (7) - Can't uninstall a license file which is in use. generalLicensingFailure (8) - General error from license Manager. none (9) - no install/uninstall/update operation is performed. licenseExpiryConflict(10) - License exists for the feature. invalidLicenseCount(11) - License count is invalid for the feature. notThisHost (12) - License host-id in the license file doesn't match. licenseInGraceExceeded (13) - Number of licenses in grace period is more than the number in install license file. licenseFileNotFound (14) - License file not found, for install / uninstall / update operation. licenseFileMissing (15) - A previously installed license file is found missing. invalidLicenseFileExtension (16) - License file does not have a .lic extension. invalidURI (17) - Invalid license file URI, specified for install operation. noDemoLicenseSupport (18) - Demo License Not Supported. invalidPlatform (19) - Invalid Platform. licenseServerBusy (20) - License server is busy. Retry in a few seconds. invalidLicenseFeature (21) - Invalid license feature. noFeatureSupport (22) - License server does not support this feature. emptyLicenseFile (23) - License file has no features. invalidServerLine (24) - SERVER line in license file should have 'this_host ANY'. invalidVendorLine (25) - VENDOR line in license should have 'cisco'. invalidLicFilenameSize (26) - If filename size exceeds 30 chars. permanetLicenseExpiryConflict (27) - Permanent license exists for feature.")
_ClmLicenseRequestSpinLock_Type = TestAndIncr
_ClmLicenseRequestSpinLock_Object = MibScalar
clmLicenseRequestSpinLock = _ClmLicenseRequestSpinLock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 6),
    _ClmLicenseRequestSpinLock_Type()
)
clmLicenseRequestSpinLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseRequestSpinLock.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestSpinLock.setDescription("This object is used to facilitate modification of clmLicenseRequestFeatureName , clmLicenseRequestAppName and clmLicenseRequestCommand objects by multiple managers. The procedure for modifying the above three objects are as follows: 1. Determine new values for clmLicenseRequestFeatureName, clmLicenseRequestAppName and clmLicenseConfigCommand. 2. Retrieve the value of clmLicenseRequestSpinLock. 3. Set the value of clmLicenseRequestSpinLock to the retrieved value, and (in the same PDU) the value of clmLicenseRequestFeatureName to the new value. If the set fails for the clmLicenseRequestSpinLock object, go back to step 2. 4. Set the value of clmLicenseRequestSpinLock to the retrieved value incremented by one, and (in the same PDU) the value of clmLicenseRequestAppName to its new value. If the set fails for clmLicenseRequestSpinLock, go back to step 2. 5. Set the value of clmLicenseRequestSpinLock to the retrieved value incremented by two, and (in the same PDU) the value of clmLicenseRequestCommand to 'checkIn' or 'checkOut'. If the set fails for clmLicenseRequestSpinLock, go back to step 2. Note that if it's possible to include clmLicenseRequestAppName and/or clmLicenseRequestCommand in the (Set Request) PDU of an earlier step, then step 4 and/or 5, can be eliminated.")


class _ClmLicenseRequestFeatureName_Type(SnmpAdminString):
    """Custom type clmLicenseRequestFeatureName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_ClmLicenseRequestFeatureName_Type.__name__ = "SnmpAdminString"
_ClmLicenseRequestFeatureName_Object = MibScalar
clmLicenseRequestFeatureName = _ClmLicenseRequestFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 7),
    _ClmLicenseRequestFeatureName_Type()
)
clmLicenseRequestFeatureName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseRequestFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestFeatureName.setDescription("This object represents the licensed feature name, requested for checkin / checkout a license. This object MUST be set to a valid value before or concurrently with setting the value of the clmLicenseRequestCommand object to 'checkIn' or 'checkOut'.")


class _ClmLicenseRequestAppName_Type(SnmpAdminString):
    """Custom type clmLicenseRequestAppName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_ClmLicenseRequestAppName_Type.__name__ = "SnmpAdminString"
_ClmLicenseRequestAppName_Object = MibScalar
clmLicenseRequestAppName = _ClmLicenseRequestAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 8),
    _ClmLicenseRequestAppName_Type()
)
clmLicenseRequestAppName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseRequestAppName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestAppName.setDescription("This object is used to optionally associate an ID with a license checkin/checkout request for the feature name specified in the 'clmLicenseRequestFeatureName' object. The application can choose to set a meaningful name for this object. If 2 requests have the same value for clmLicenseRequestAppName then they are treated as same requests. If this object is not set or contains zero length string then each checkin/checkout request is treated as a distinct request.")


class _ClmLicenseRequestCommand_Type(Integer32):
    """Custom type clmLicenseRequestCommand based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("checkIn", 1),
          ("checkOut", 2),
          ("noOp", 3))
    )


_ClmLicenseRequestCommand_Type.__name__ = "Integer32"
_ClmLicenseRequestCommand_Object = MibScalar
clmLicenseRequestCommand = _ClmLicenseRequestCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 9),
    _ClmLicenseRequestCommand_Type()
)
clmLicenseRequestCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmLicenseRequestCommand.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestCommand.setDescription("The command to be executed. Command Remarks checkIn checkin a license for the feature name specified thru 'clmLicenseRequestFeatureName' object. checkOut checkout a license for the feature name specified thru 'clmLicenseRequestFeatureName' object. noOp no operation will be performed. The value of this object when read is always 'noOp'.")


class _ClmLicenseRequestCommandStatus_Type(Integer32):
    """Custom type clmLicenseRequestCommandStatus based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("success", 1),
          ("none", 2),
          ("licenseDenied", 3),
          ("licenseTooMany", 4),
          ("generalLicensingFailure", 5),
          ("invalidFeature", 6),
          ("licenseExpired", 7),
          ("licenseServerDown", 8))
    )


_ClmLicenseRequestCommandStatus_Type.__name__ = "Integer32"
_ClmLicenseRequestCommandStatus_Object = MibScalar
clmLicenseRequestCommandStatus = _ClmLicenseRequestCommandStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 2, 10),
    _ClmLicenseRequestCommandStatus_Type()
)
clmLicenseRequestCommandStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseRequestCommandStatus.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestCommandStatus.setDescription("The status of the license checkin/checkout operation. success (1) - license checkin/checkout operation completed successfully. none (2) - no license checkin/checkout operation is performed. licenseDenied (3) - No license available for the requested feature. licenseTooMany (4) - license count exceed for counted license. generalLicensingFailure (5) - General error from license Manager. invalidFeature (6) - Invalid license feature. licenseExpired (7) - License expired. licenseServerDown (8) - License server down. .")
_ClmLicenseInformation_ObjectIdentity = ObjectIdentity
clmLicenseInformation = _ClmLicenseInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3)
)


class _ClmNoOfLicenseFilesInstalled_Type(Integer32):
    """Custom type clmNoOfLicenseFilesInstalled based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_ClmNoOfLicenseFilesInstalled_Type.__name__ = "Integer32"
_ClmNoOfLicenseFilesInstalled_Object = MibScalar
clmNoOfLicenseFilesInstalled = _ClmNoOfLicenseFilesInstalled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 1),
    _ClmNoOfLicenseFilesInstalled_Type()
)
clmNoOfLicenseFilesInstalled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmNoOfLicenseFilesInstalled.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfLicenseFilesInstalled.setDescription("This object represents the number of license files currently installed on this system.")
_ClmLicenseFileContentsTable_Object = MibTable
clmLicenseFileContentsTable = _ClmLicenseFileContentsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2)
)
if mibBuilder.loadTexts:
    clmLicenseFileContentsTable.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileContentsTable.setDescription("Contains information about all the license files installed on the system. License file is a 'textual file' provided by the CISCO-CCO, when the user buys the license. This file contains licensing details for one or more 'Feature License'. 'Feature License' is the specification of the permission to use a particular feature. The following attributes are specified in the 'Feature License' FEATURE - specifies the license feature name. HOSTID - specifies the hostid of the system, where the feature has to be used. For Demo license, 'HOSTID' is specified as 'HOSTID=DEMO'. permanent - specifies permanent license. uncounted- specifies the uncounted license for this feature. For counted license, instead of the attribute 'uncounted' , a number indicating the 'maximum number of concurrent usages' of this license feature is specified. The date specified in the 'Feature License', indicates the expiry date of this license feature. Other attributes in the license file are irrelevant to the user. Example: 1 - A Demo license file contents # An example ficon license FEATURE ficon cisco 1.00 31-aug-2003 uncounted HOSTID=DEMO\\ SIGN=95D7C8860EE0 Example: 2 - A Permanent license file contents SERVER this_host ANY VENDOR cisco # An example fcports license FEATURE fcports cisco 1.00 permanent 30 HOSTID=VDH=4C0A3364\\ SIGN=C3ACA6D831D6 .")
_ClmLicenseFileContentsEntry_Object = MibTableRow
clmLicenseFileContentsEntry = _ClmLicenseFileContentsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1)
)
clmLicenseFileContentsEntry.setIndexNames(
    (0, "CISCO-LICENSE-MGR-MIB", "clmLicenseFileName"),
    (0, "CISCO-LICENSE-MGR-MIB", "clmLicenseFileRowNumber"),
)
if mibBuilder.loadTexts:
    clmLicenseFileContentsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileContentsEntry.setDescription("A license file contains one or more 'rows' containing ASCII character strings, where each occurrence of an LF character terminates the 'row' containing it. A string of 255 characters after one LF character (or at the beginning of the file) which does not contain another LF character is also treated as a 'row' of the license file. This object represents information about a particular 'row' in the license file contents.")


class _ClmLicenseFileName_Type(SnmpAdminString):
    """Custom type clmLicenseFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_ClmLicenseFileName_Type.__name__ = "SnmpAdminString"
_ClmLicenseFileName_Object = MibTableColumn
clmLicenseFileName = _ClmLicenseFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1, 1),
    _ClmLicenseFileName_Type()
)
clmLicenseFileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clmLicenseFileName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileName.setDescription("Specifies the the installed License file name.")
_ClmLicenseFileRowNumber_Type = Unsigned32
_ClmLicenseFileRowNumber_Object = MibTableColumn
clmLicenseFileRowNumber = _ClmLicenseFileRowNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1, 2),
    _ClmLicenseFileRowNumber_Type()
)
clmLicenseFileRowNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clmLicenseFileRowNumber.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileRowNumber.setDescription("Represents the row number. For example, 1 for the first row, two for the second, ..., N for the last (N-th) row.")
_ClmLicenseFileTimeStamp_Type = DateAndTime
_ClmLicenseFileTimeStamp_Object = MibTableColumn
clmLicenseFileTimeStamp = _ClmLicenseFileTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1, 3),
    _ClmLicenseFileTimeStamp_Type()
)
clmLicenseFileTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseFileTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileTimeStamp.setDescription("Represents the time when the license file contents was last modified.")
_ClmLicenseFileNoOfRows_Type = Unsigned32
_ClmLicenseFileNoOfRows_Object = MibTableColumn
clmLicenseFileNoOfRows = _ClmLicenseFileNoOfRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1, 4),
    _ClmLicenseFileNoOfRows_Type()
)
clmLicenseFileNoOfRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseFileNoOfRows.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileNoOfRows.setDescription("This object represents the number of 'rows' in the license file named by the the value of the corresponding instance of 'clmLicenseFileName'.")


class _ClmLicenseFileRowContents_Type(SnmpAdminString):
    """Custom type clmLicenseFileRowContents based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_ClmLicenseFileRowContents_Type.__name__ = "SnmpAdminString"
_ClmLicenseFileRowContents_Object = MibTableColumn
clmLicenseFileRowContents = _ClmLicenseFileRowContents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 2, 1, 5),
    _ClmLicenseFileRowContents_Type()
)
clmLicenseFileRowContents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseFileRowContents.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFileRowContents.setDescription("This object represents the contents of the 'row' for which the row number is given by the value of the corresponding instance of 'clmLicenseFileRowNumber' in the license file named by the the value of the corresponding instance of 'clmLicenseFileName'.")


class _ClmNoOfLicensedFeatures_Type(Integer32):
    """Custom type clmNoOfLicensedFeatures based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_ClmNoOfLicensedFeatures_Type.__name__ = "Integer32"
_ClmNoOfLicensedFeatures_Object = MibScalar
clmNoOfLicensedFeatures = _ClmNoOfLicensedFeatures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 3),
    _ClmNoOfLicensedFeatures_Type()
)
clmNoOfLicensedFeatures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmNoOfLicensedFeatures.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfLicensedFeatures.setDescription("This object represents the current number of entries in the clmLicenseFeatureUsageTable. Indicates the number of licensed features in the local system.")
_ClmLicenseFeatureUsageTable_Object = MibTable
clmLicenseFeatureUsageTable = _ClmLicenseFeatureUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4)
)
if mibBuilder.loadTexts:
    clmLicenseFeatureUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFeatureUsageTable.setDescription("Represents the current license usage on the system. Contains one entry for each licensed feature in system.")
_ClmLicenseFeatureUsageEntry_Object = MibTableRow
clmLicenseFeatureUsageEntry = _ClmLicenseFeatureUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1)
)
clmLicenseFeatureUsageEntry.setIndexNames(
    (0, "CISCO-LICENSE-MGR-MIB", "clmLicenseFeatureName"),
)
if mibBuilder.loadTexts:
    clmLicenseFeatureUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFeatureUsageEntry.setDescription("Licensing information for a particular feature can appear in multiple license files. This object contains the consolidated licensing information for the particular feature from all the installed license files.")


class _ClmLicenseFeatureName_Type(SnmpAdminString):
    """Custom type clmLicenseFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_ClmLicenseFeatureName_Type.__name__ = "SnmpAdminString"
_ClmLicenseFeatureName_Object = MibTableColumn
clmLicenseFeatureName = _ClmLicenseFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 1),
    _ClmLicenseFeatureName_Type()
)
clmLicenseFeatureName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clmLicenseFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFeatureName.setDescription("This object represents the name of the licensed feature.")


class _ClmLicenseFlag_Type(Bits):
    """Custom type clmLicenseFlag based on Bits"""
    namedValues = NamedValues(
        *(("demo", 0),
          ("permanent", 1),
          ("counted", 2),
          ("unlicensed", 3),
          ("inGracePeriod", 4),
          ("inHonorPeriod", 5))
    )

_ClmLicenseFlag_Type.__name__ = "Bits"
_ClmLicenseFlag_Object = MibTableColumn
clmLicenseFlag = _ClmLicenseFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 2),
    _ClmLicenseFlag_Type()
)
clmLicenseFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseFlag.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFlag.setDescription("Information about the license type. bit positions, 0 - demo license, if bit is set. 1 - permanent license, if bit is set. permanent means, the license for the feature has no expiry date. if bit is reset, then the license for the feature has expiry date. 2 - counted license, if bit is set. uncounted license, if bit is reset. 3 - unlicensed, if bit is set, means no license for this feature is installed. 4 - feature is in grace period, if bit is set. This means that applications are allowed to to use this feature license till the expiry of the grace period, mentioned in the corresponding instance of 'clmLicenseGracePeriodLeft' object. Feature is not in grace period, if bit is reset. 5 - feature is in honor period, if bit is set. This means that applications are allowed to use this feature license even though there is no corresponding license installed. when 'unlicensed' (i.e.) bit '3' is set, then the value of bit 0,1 and 2 are irrelevant. Whether or not this value can have 'demo' and 'permanent' set at the same time is a policy issue, and some implementations will prohibit such usage.")


class _ClmNoOfLicenseMaxUsages_Type(Integer32):
    """Custom type clmNoOfLicenseMaxUsages based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ClmNoOfLicenseMaxUsages_Type.__name__ = "Integer32"
_ClmNoOfLicenseMaxUsages_Object = MibTableColumn
clmNoOfLicenseMaxUsages = _ClmNoOfLicenseMaxUsages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 3),
    _ClmNoOfLicenseMaxUsages_Type()
)
clmNoOfLicenseMaxUsages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmNoOfLicenseMaxUsages.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfLicenseMaxUsages.setDescription("Maximum number of concurrent usages of this license feature. This is the cumulative license usage count for this feature from all the installed license files, containing this feature's license information. If the clmLicenseFlag object has value of bit 2 'reset', ( means uncounted license), then the value of this object is irrelevant.")


class _ClmNoOfMissingUsageLicenses_Type(Integer32):
    """Custom type clmNoOfMissingUsageLicenses based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ClmNoOfMissingUsageLicenses_Type.__name__ = "Integer32"
_ClmNoOfMissingUsageLicenses_Object = MibTableColumn
clmNoOfMissingUsageLicenses = _ClmNoOfMissingUsageLicenses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 4),
    _ClmNoOfMissingUsageLicenses_Type()
)
clmNoOfMissingUsageLicenses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmNoOfMissingUsageLicenses.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfMissingUsageLicenses.setDescription("This object represents the number of missing usage licenses of this feature, when one or more installed license files containing this feature's license, are missing in the local system. Under normal condition, the value of this object is '0'.")


class _ClmNoOfLicenseCurrentUsages_Type(Integer32):
    """Custom type clmNoOfLicenseCurrentUsages based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ClmNoOfLicenseCurrentUsages_Type.__name__ = "Integer32"
_ClmNoOfLicenseCurrentUsages_Object = MibTableColumn
clmNoOfLicenseCurrentUsages = _ClmNoOfLicenseCurrentUsages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 5),
    _ClmNoOfLicenseCurrentUsages_Type()
)
clmNoOfLicenseCurrentUsages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmNoOfLicenseCurrentUsages.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfLicenseCurrentUsages.setDescription("Represents the number of current usages of this licensed feature.")
_ClmLicenseExpiryDate_Type = DateAndTime
_ClmLicenseExpiryDate_Object = MibTableColumn
clmLicenseExpiryDate = _ClmLicenseExpiryDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 6),
    _ClmLicenseExpiryDate_Type()
)
clmLicenseExpiryDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseExpiryDate.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseExpiryDate.setDescription("Expiry date of the licensed feature. If the corresponding instances of clmLicenseFlag indicates 'permanent' or 'unlicensed' , then the value of this object is irrelevant.")


class _ClmLicenseGracePeriod_Type(Integer32):
    """Custom type clmLicenseGracePeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5184000),
    )


_ClmLicenseGracePeriod_Type.__name__ = "Integer32"
_ClmLicenseGracePeriod_Object = MibTableColumn
clmLicenseGracePeriod = _ClmLicenseGracePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 7),
    _ClmLicenseGracePeriod_Type()
)
clmLicenseGracePeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseGracePeriod.setStatus("deprecated")
if mibBuilder.loadTexts:
    clmLicenseGracePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    clmLicenseGracePeriod.setDescription("This object represents the grace period left for this feature, in seconds. Grace period is the number of seconds either an unlicensed feature or a feature whose license has expired is allowed to run. The value of this object is relevant only when the corresponding instances of clmLicenseFlag indicates 'ingraceperiod'.")
_ClmLicenseEnabled_Type = TruthValue
_ClmLicenseEnabled_Object = MibTableColumn
clmLicenseEnabled = _ClmLicenseEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 8),
    _ClmLicenseEnabled_Type()
)
clmLicenseEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseEnabled.setDescription("This object represents whether the license is enabled or not. The value 'true' signifies that license is enabled. The value 'false' signifies that the license is disabled.")


class _ClmLicenseGracePeriodLeft_Type(Unsigned32):
    """Custom type clmLicenseGracePeriodLeft based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_ClmLicenseGracePeriodLeft_Type.__name__ = "Unsigned32"
_ClmLicenseGracePeriodLeft_Object = MibTableColumn
clmLicenseGracePeriodLeft = _ClmLicenseGracePeriodLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 9),
    _ClmLicenseGracePeriodLeft_Type()
)
clmLicenseGracePeriodLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseGracePeriodLeft.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseGracePeriodLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    clmLicenseGracePeriodLeft.setDescription("This object represents the grace period left for this license feature, in seconds. Grace period is the number of seconds either an unlicensed feature or a feature whose license has expired is allowed to run. The value of this object is relevant only when the corresponding instances of clmLicenseFlag indicates 'ingraceperiod'. If the corresponding instanses of clmLicenseFlag indicates 'inhonorperiod', this object represents the honor period start for this license feature, in seconds. Honor period is the number of seconds either an unlicensed feature or a feature whose license has expired is running.")


class _ClmLicenseDefaultLicenses_Type(Unsigned32):
    """Custom type clmLicenseDefaultLicenses based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_ClmLicenseDefaultLicenses_Type.__name__ = "Unsigned32"
_ClmLicenseDefaultLicenses_Object = MibTableColumn
clmLicenseDefaultLicenses = _ClmLicenseDefaultLicenses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 4, 1, 10),
    _ClmLicenseDefaultLicenses_Type()
)
clmLicenseDefaultLicenses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseDefaultLicenses.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseDefaultLicenses.setDescription("This object represents the maximum number of concurrent usages of this license feature that is included by default. The value of this object is relevant only when the corresponding instances of clmLicenseFlag indicates 'counted' (value of bit 2 'set')")
_ClmFeatureUsageDetailsTable_Object = MibTable
clmFeatureUsageDetailsTable = _ClmFeatureUsageDetailsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 5)
)
if mibBuilder.loadTexts:
    clmFeatureUsageDetailsTable.setStatus("current")
if mibBuilder.loadTexts:
    clmFeatureUsageDetailsTable.setDescription("Represents the list of applications which have checked out the licensed features.")
_ClmFeatureUsageDetailsEntry_Object = MibTableRow
clmFeatureUsageDetailsEntry = _ClmFeatureUsageDetailsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 5, 1)
)
clmFeatureUsageDetailsEntry.setIndexNames(
    (0, "CISCO-LICENSE-MGR-MIB", "clmLicenseFeatureName"),
    (0, "CISCO-LICENSE-MGR-MIB", "clmLicensedAppIndex"),
)
if mibBuilder.loadTexts:
    clmFeatureUsageDetailsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clmFeatureUsageDetailsEntry.setDescription("An Entry represents an application instance which has checked out a license for the feature.")
_ClmLicensedAppIndex_Type = Unsigned32
_ClmLicensedAppIndex_Object = MibTableColumn
clmLicensedAppIndex = _ClmLicensedAppIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 5, 1, 1),
    _ClmLicensedAppIndex_Type()
)
clmLicensedAppIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clmLicensedAppIndex.setStatus("current")
if mibBuilder.loadTexts:
    clmLicensedAppIndex.setDescription("This is an index to the applications for a licensed feature.")


class _ClmLicensedAppName_Type(SnmpAdminString):
    """Custom type clmLicensedAppName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_ClmLicensedAppName_Type.__name__ = "SnmpAdminString"
_ClmLicensedAppName_Object = MibTableColumn
clmLicensedAppName = _ClmLicensedAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 5, 1, 2),
    _ClmLicensedAppName_Type()
)
clmLicensedAppName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicensedAppName.setStatus("current")
if mibBuilder.loadTexts:
    clmLicensedAppName.setDescription("Represents the name of the application instance, which has checked out the feature. It is the value of 'clmLicenseRequestAppName' object set while checking out the license.")
_ClmLicenseViolationWarnFlag_Type = TruthValue
_ClmLicenseViolationWarnFlag_Object = MibScalar
clmLicenseViolationWarnFlag = _ClmLicenseViolationWarnFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 6),
    _ClmLicenseViolationWarnFlag_Type()
)
clmLicenseViolationWarnFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmLicenseViolationWarnFlag.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseViolationWarnFlag.setDescription("If one or more application instance has checked out any feature, without a valid license file installed for that feature in the system, is termed as 'License Violation'. This object indicates whether any license violation has been detected in the system and the grace period left for the corresponding feature is less than '30' days. The value of this object set to 'true' indicates a 'License Violation' detected in the system , and the grace period left for the corresponding feature is less than 30 days. The value of this object set to 'false' indicates either there is 'NO License Violation' detected in the system, or a 'License Violation' is detected, but the grace period left for the corresponding feature is more than 30 days.")
_ClmPortLicensingTable_Object = MibTable
clmPortLicensingTable = _ClmPortLicensingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 7)
)
if mibBuilder.loadTexts:
    clmPortLicensingTable.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicensingTable.setDescription("This table contains information about port licensing. Each entry of this table represents one license of a particular type for the interface identified by ifIndex. The agent creates one entry in this table for each type of license for which a given interface is capable of being eligible. An interface which is not capable of being eligible for any type of license will not be represented in this table.")
_ClmPortLicensingEntry_Object = MibTableRow
clmPortLicensingEntry = _ClmPortLicensingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 7, 1)
)
clmPortLicensingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-LICENSE-MGR-MIB", "clmPortLicensingType"),
)
if mibBuilder.loadTexts:
    clmPortLicensingEntry.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicensingEntry.setDescription("Each entry contains port licensing information for an interface.")
_ClmPortLicensingType_Type = ClmLicenseType
_ClmPortLicensingType_Object = MibTableColumn
clmPortLicensingType = _ClmPortLicensingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 7, 1, 1),
    _ClmPortLicensingType_Type()
)
clmPortLicensingType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clmPortLicensingType.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicensingType.setDescription("Type of license which can be acquired on a given interface.")


class _ClmPortLicensingConfig_Type(Integer32):
    """Custom type clmPortLicensingConfig based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("eligible", 1),
          ("inEligible", 2),
          ("acquire", 3))
    )


_ClmPortLicensingConfig_Type.__name__ = "Integer32"
_ClmPortLicensingConfig_Object = MibTableColumn
clmPortLicensingConfig = _ClmPortLicensingConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 7, 1, 2),
    _ClmPortLicensingConfig_Type()
)
clmPortLicensingConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clmPortLicensingConfig.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicensingConfig.setDescription("This object is used to assign the state of a port license for an interface. This object is configurable by the network management application. 'eligible' - the interface will be configured to be eligible to acquire a given port license. 'inEligible' - the interface will be configured not to be eligible to acquire a given port license. If the interface has already acquired a port license, the license is released and the interface is then configured not to be eligible to acquire port license. 'acquire' - the interface will first be made eligible to acquire a port license, and will then attempt to acquire one. If a port license is available, the interface will acquire it and this object's value will remain as 'acquire'. If port licenses are insufficient, the interface is made eligible, and this object's value will become 'eligible'. Given that there are enough port licenses available, a port license will be acquired on a given interface only under the following conditions: 1. The user configures this object to 'acquire' (OR) 2. When a linkUp notification (defined in IF-MIB) is generated on a Fibre Channel interface for which the value of fcIfPortType (defined in CISCO-FC-FE-MIB) is 'internal', and the value of clmPortLicensingConfig is 'eligible'. The conditions under which a port license will be acquired when a linkUp notification is generated on other types of interfaces will be added to this definition in the future, as and when appropriate.")


class _ClmPortLicensingOper_Type(Integer32):
    """Custom type clmPortLicensingOper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notAcquired", 1),
          ("acquired", 2))
    )


_ClmPortLicensingOper_Type.__name__ = "Integer32"
_ClmPortLicensingOper_Object = MibTableColumn
clmPortLicensingOper = _ClmPortLicensingOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 7, 1, 3),
    _ClmPortLicensingOper_Type()
)
clmPortLicensingOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmPortLicensingOper.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicensingOper.setDescription("This object gives the current state of port license on the interface. 'notAcquired' - the interface has not acquired port license 'acquired' - the interface has acquired port license.")
_ClmPortLicCountTable_Object = MibTable
clmPortLicCountTable = _ClmPortLicCountTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8)
)
if mibBuilder.loadTexts:
    clmPortLicCountTable.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountTable.setDescription("This table maintains count-based statistics of the system related to port licensing. The entries of this table are indexed based on clmPortLicensingType. The agent creates one entry in this table for each value of clmPortLicensingType.")
_ClmPortLicCountEntry_Object = MibTableRow
clmPortLicCountEntry = _ClmPortLicCountEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8, 1)
)
clmPortLicCountEntry.setIndexNames(
    (0, "CISCO-LICENSE-MGR-MIB", "clmPortLicensingType"),
)
if mibBuilder.loadTexts:
    clmPortLicCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountEntry.setDescription("An entry in the clmPortLicCountTable. Each entry consists of the following four counts related to port licensing, for a given clmPortLicensingType: 1. Maximum number of port licenses that can be acquired, 2. Number of port licenses that are currently acquired, 3. Maximum number of internal port licenses that can be acquired, if internal port licenses are applicable, and 4. Number of internal port licenses that are currently acquired, if internal port licenses are applicable. Any one of these four counts that does not pertain to the given clmPortLicensingType will not be instantiated in this entry.")
_ClmPortLicCountMax_Type = Unsigned32
_ClmPortLicCountMax_Object = MibTableColumn
clmPortLicCountMax = _ClmPortLicCountMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8, 1, 1),
    _ClmPortLicCountMax_Type()
)
clmPortLicCountMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmPortLicCountMax.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountMax.setDescription("This object gives the maximum number port licenses that can be acquired for the given clmPortLicensingType.")
_ClmPortLicCountUsed_Type = Gauge32
_ClmPortLicCountUsed_Object = MibTableColumn
clmPortLicCountUsed = _ClmPortLicCountUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8, 1, 2),
    _ClmPortLicCountUsed_Type()
)
clmPortLicCountUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmPortLicCountUsed.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountUsed.setUnits("licenses")
if mibBuilder.loadTexts:
    clmPortLicCountUsed.setDescription("This object gives the number of port licenses that are currently acquired for the given clmPortLicensingType.")
_ClmPortLicCountMaxInternal_Type = Unsigned32
_ClmPortLicCountMaxInternal_Object = MibTableColumn
clmPortLicCountMaxInternal = _ClmPortLicCountMaxInternal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8, 1, 3),
    _ClmPortLicCountMaxInternal_Type()
)
clmPortLicCountMaxInternal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmPortLicCountMaxInternal.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountMaxInternal.setDescription("This object gives the maximum number of internal port licenses that can be acquired for a given clmPortLicensingType. To obtain the maximum number of external port licenses that can be acquired, the user needs to obtain clmPortLicCountMax and subtract clmPortLicCountMaxInternal from it.")
_ClmPortLicCountUsedInternal_Type = Gauge32
_ClmPortLicCountUsedInternal_Object = MibTableColumn
clmPortLicCountUsedInternal = _ClmPortLicCountUsedInternal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 8, 1, 4),
    _ClmPortLicCountUsedInternal_Type()
)
clmPortLicCountUsedInternal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmPortLicCountUsedInternal.setStatus("current")
if mibBuilder.loadTexts:
    clmPortLicCountUsedInternal.setUnits("licenses")
if mibBuilder.loadTexts:
    clmPortLicCountUsedInternal.setDescription("This object gives the number of internal port licenses that are currently acquired for a given clmPortLicensingType. To obtain the number of external port licenses currently acquired, the user needs to obtain clmPortLicCountUsed and subtract clmPortLicCountUsedInternal from it.")
_ClmLicenseFeatureStatus_ObjectIdentity = ObjectIdentity
clmLicenseFeatureStatus = _ClmLicenseFeatureStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9)
)
_ClmMaxSslTransactions_Type = Integer32
_ClmMaxSslTransactions_Object = MibScalar
clmMaxSslTransactions = _ClmMaxSslTransactions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9, 1),
    _ClmMaxSslTransactions_Type()
)
clmMaxSslTransactions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmMaxSslTransactions.setStatus("current")
if mibBuilder.loadTexts:
    clmMaxSslTransactions.setDescription("This object represents the maximum number of ssl transactions allowed per second for the license purchased.")
_ClmMaxVirtualizedContext_Type = Integer32
_ClmMaxVirtualizedContext_Object = MibScalar
clmMaxVirtualizedContext = _ClmMaxVirtualizedContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9, 2),
    _ClmMaxVirtualizedContext_Type()
)
clmMaxVirtualizedContext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmMaxVirtualizedContext.setStatus("current")
if mibBuilder.loadTexts:
    clmMaxVirtualizedContext.setDescription("This object represents the maximum number of virtualized context available for the license purchased.")
_ClmModuleBandwidth_Type = Integer32
_ClmModuleBandwidth_Object = MibScalar
clmModuleBandwidth = _ClmModuleBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9, 3),
    _ClmModuleBandwidth_Type()
)
clmModuleBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmModuleBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    clmModuleBandwidth.setUnits("Gbps")
if mibBuilder.loadTexts:
    clmModuleBandwidth.setDescription("This object represents the maximum bandwidth in Gbps allowed for the license purchased.")
_ClmCompressionPerformance_Type = Integer32
_ClmCompressionPerformance_Object = MibScalar
clmCompressionPerformance = _ClmCompressionPerformance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9, 4),
    _ClmCompressionPerformance_Type()
)
clmCompressionPerformance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmCompressionPerformance.setStatus("current")
if mibBuilder.loadTexts:
    clmCompressionPerformance.setUnits("Mbps")
if mibBuilder.loadTexts:
    clmCompressionPerformance.setDescription("This object represents the compression performance in Mbps allowed for the license purchased.")
_ClmWebOptimization_Type = Integer32
_ClmWebOptimization_Object = MibScalar
clmWebOptimization = _ClmWebOptimization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 1, 3, 9, 5),
    _ClmWebOptimization_Type()
)
clmWebOptimization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clmWebOptimization.setStatus("current")
if mibBuilder.loadTexts:
    clmWebOptimization.setUnits("Cps")
if mibBuilder.loadTexts:
    clmWebOptimization.setDescription("This object represents the maximum value of web optimization in cps allowed for the license purchased.")
_CiscoLicenseMgrMIBConform_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrMIBConform = _CiscoLicenseMgrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2)
)
_CiscoLicenseMgrCompliances_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrCompliances = _CiscoLicenseMgrCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1)
)
_CiscoLicenseMgrGroups_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrGroups = _CiscoLicenseMgrGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2)
)
_CiscoLicenseMgrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrMIBNotifs = _CiscoLicenseMgrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3)
)
_CiscoLicenseMgrNotifications_ObjectIdentity = ObjectIdentity
ciscoLicenseMgrNotifications = _CiscoLicenseMgrNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3, 0)
)

# Managed Objects groups

clmLicenseInstallGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 1)
)
clmLicenseInstallGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmHostId"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseConfigSpinLock"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileURI"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileTargetName"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseConfigCommand"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseConfigCommandStatus"))
)
if mibBuilder.loadTexts:
    clmLicenseInstallGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseInstallGroup.setDescription("A collection of objects for license file installation or uninstallation or updating.")

clmNoOfInstalledLicensesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 2)
)
clmNoOfInstalledLicensesGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseFilesInstalled"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicensedFeatures"))
)
if mibBuilder.loadTexts:
    clmNoOfInstalledLicensesGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmNoOfInstalledLicensesGroup.setDescription("Objects indicating the number of licenses files & the number of licensed features installed on the system.")

clmLicenseInformationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 3)
)
clmLicenseInformationGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseFileTimeStamp"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileNoOfRows"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileRowContents"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFlag"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseMaxUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfMissingUsageLicenses"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseCurrentUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseGracePeriod"))
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    clmLicenseInformationGroup.setDescription("A group containing objects providing information about the license file contents and the licensed features on the system.")

clmNotificationsEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 4)
)
clmNotificationsEnableGroup.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnable")
)
if mibBuilder.loadTexts:
    clmNotificationsEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmNotificationsEnableGroup.setDescription("Object for enabling the notifications specified in clmNotificationGroup.")

clmLicenseRequestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 6)
)
clmLicenseRequestGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestSpinLock"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestFeatureName"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestAppName"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestCommand"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestCommandStatus"))
)
if mibBuilder.loadTexts:
    clmLicenseRequestGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseRequestGroup.setDescription("A collection of objects for the license checkin (or) checkout for the licensed feature.")

clmLicenseInformationGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 7)
)
clmLicenseInformationGroup1.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseFileTimeStamp"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileNoOfRows"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileRowContents"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFlag"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseMaxUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfMissingUsageLicenses"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseCurrentUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseGracePeriod"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicensedAppName"))
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    clmLicenseInformationGroup1.setDescription("A group containing objects providing information about the license file contents and the licensed features on the system.")

clmLicenseInformationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 8)
)
clmLicenseInformationGroup2.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseFileTimeStamp"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileNoOfRows"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileRowContents"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFlag"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseMaxUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfMissingUsageLicenses"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseCurrentUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseGracePeriod"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicensedAppName"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseViolationWarnFlag"))
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    clmLicenseInformationGroup2.setDescription("A group containing objects providing information about the license file contents and the licensed features on the system.")

clmLicenseInformationGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 9)
)
clmLicenseInformationGroupSup1.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmLicenseEnabled")
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseInformationGroupSup1.setDescription("A group containing an object providing information on whether license is enabled or not.")

clmLicenseInformationGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 10)
)
clmLicenseInformationGroup3.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseFileTimeStamp"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileNoOfRows"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileRowContents"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFlag"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseMaxUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfMissingUsageLicenses"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfLicenseCurrentUsages"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseGracePeriodLeft"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicensedAppName"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseViolationWarnFlag"))
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroup3.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseInformationGroup3.setDescription("A group containing objects providing information about the license file contents and the licensed features on the system.")

clmLicenseInformationGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 11)
)
clmLicenseInformationGroupSup2.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmLicenseDefaultLicenses")
)
if mibBuilder.loadTexts:
    clmLicenseInformationGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseInformationGroupSup2.setDescription("A group containing objects providing information about the number of default licenses of a given licensed feature.")

clmLicenseInformationPortLicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 12)
)
clmLicenseInformationPortLicGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmPortLicensingConfig"),
        ("CISCO-LICENSE-MGR-MIB", "clmPortLicensingOper"),
        ("CISCO-LICENSE-MGR-MIB", "clmPortLicCountMax"),
        ("CISCO-LICENSE-MGR-MIB", "clmPortLicCountUsed"),
        ("CISCO-LICENSE-MGR-MIB", "clmPortLicCountMaxInternal"),
        ("CISCO-LICENSE-MGR-MIB", "clmPortLicCountUsedInternal"))
)
if mibBuilder.loadTexts:
    clmLicenseInformationPortLicGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseInformationPortLicGroup.setDescription("A group containing objects providing information about port licensing.")

clmLicenseFeatureStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 13)
)
clmLicenseFeatureStatusGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmMaxSslTransactions"),
        ("CISCO-LICENSE-MGR-MIB", "clmMaxVirtualizedContext"),
        ("CISCO-LICENSE-MGR-MIB", "clmModuleBandwidth"),
        ("CISCO-LICENSE-MGR-MIB", "clmCompressionPerformance"),
        ("CISCO-LICENSE-MGR-MIB", "clmWebOptimization"))
)
if mibBuilder.loadTexts:
    clmLicenseFeatureStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    clmLicenseFeatureStatusGroup.setDescription("A group containing objects providing information about different licensed feature on the system.")


# Notification objects

clmLicenseExpiryNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3, 0, 1)
)
clmLicenseExpiryNotify.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate")
)
if mibBuilder.loadTexts:
    clmLicenseExpiryNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clmLicenseExpiryNotify.setDescription("A clmLicenseCountExpiryNotify is sent, when a feature license expires.")

clmNoLicenseForFeatureNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3, 0, 2)
)
clmNoLicenseForFeatureNotify.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmLicenseGracePeriodLeft")
)
if mibBuilder.loadTexts:
    clmNoLicenseForFeatureNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clmNoLicenseForFeatureNotify.setDescription("A 'clmNoLicenseForFeatureNotify' is sent, when an license is issued for a feature which does not have license. The license will expire after a grace period, which is mentioned in the 'clmLicenseGracePeriodLeft' object of this notification. This notification is also sent once every 24 hours from the start of the grace period. In the last 7 days before grace period expiry this notification is sent once every hour.")

clmLicenseFileMissingNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3, 0, 3)
)
clmLicenseFileMissingNotify.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmNoOfMissingUsageLicenses")
)
if mibBuilder.loadTexts:
    clmLicenseFileMissingNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clmLicenseFileMissingNotify.setDescription("A clmLicenseFileMissingNotify is generated when the system detects that one or more installed license files are missing. To correct this fault, any files which might be missing should be reinstalled, e.g., if it's unknown which ones are missing, then all files can be re-installed, ignoring any 'duplicate license' messages.")

clmLicenseExpiryWarningNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 3, 0, 4)
)
clmLicenseExpiryWarningNotify.setObjects(
    ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryDate")
)
if mibBuilder.loadTexts:
    clmLicenseExpiryWarningNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clmLicenseExpiryWarningNotify.setDescription("A 'clmLicenseExpiryWarningNotify' is sent, when an license issued for a feature is going to expire, and the feature is use. This notification is sent once in a day starting 30 days before license expiry. In the last 7 days before expiry this notification is sent once every hour. The license will expire on the date and time, mentioned in the 'clmLicenseExpiryDate' object of this notification.")


# Notifications groups

clmNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 2, 5)
)
clmNotificationGroup.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryNotify"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoLicenseForFeatureNotify"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFileMissingNotify"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseExpiryWarningNotify"))
)
if mibBuilder.loadTexts:
    clmNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clmNotificationGroup.setDescription("A collection of notifications for license manager.")


# Agent capabilities


# Module compliance

ciscoLicenseMgrCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 1)
)
ciscoLicenseMgrCompliance.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")

ciscoLicenseMgrCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 2)
)
ciscoLicenseMgrCompliance1.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup1"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance1.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")

ciscoLicenseMgrCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 3)
)
ciscoLicenseMgrCompliance2.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup2"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance2.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")

ciscoLicenseMgrCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 4)
)
ciscoLicenseMgrCompliance3.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup3"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance3.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")

ciscoLicenseMgrCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 5)
)
ciscoLicenseMgrCompliance4.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup3"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroupSup2"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationPortLicGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance4.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")

ciscoLicenseMgrCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 369, 2, 1, 6)
)
ciscoLicenseMgrCompliance5.setObjects(
      *(("CISCO-LICENSE-MGR-MIB", "clmLicenseInstallGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseRequestGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNoOfInstalledLicensesGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroup3"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationsEnableGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmNotificationGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroupSup2"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationPortLicGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseFeatureStatusGroup"),
        ("CISCO-LICENSE-MGR-MIB", "clmLicenseInformationGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCompliance5.setDescription("Compliance statement for CISCO-LICENSE-MGR-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LICENSE-MGR-MIB",
    **{"ClmLicenseType": ClmLicenseType,
       "ciscoLicenseMgrMIB": ciscoLicenseMgrMIB,
       "ciscoLicenseMgrMIBObjects": ciscoLicenseMgrMIBObjects,
       "ciscoLicenseMgrConfig": ciscoLicenseMgrConfig,
       "clmHostId": clmHostId,
       "clmNotificationsEnable": clmNotificationsEnable,
       "clmLicenseConfiguration": clmLicenseConfiguration,
       "clmLicenseConfigSpinLock": clmLicenseConfigSpinLock,
       "clmLicenseFileURI": clmLicenseFileURI,
       "clmLicenseFileTargetName": clmLicenseFileTargetName,
       "clmLicenseConfigCommand": clmLicenseConfigCommand,
       "clmLicenseConfigCommandStatus": clmLicenseConfigCommandStatus,
       "clmLicenseRequestSpinLock": clmLicenseRequestSpinLock,
       "clmLicenseRequestFeatureName": clmLicenseRequestFeatureName,
       "clmLicenseRequestAppName": clmLicenseRequestAppName,
       "clmLicenseRequestCommand": clmLicenseRequestCommand,
       "clmLicenseRequestCommandStatus": clmLicenseRequestCommandStatus,
       "clmLicenseInformation": clmLicenseInformation,
       "clmNoOfLicenseFilesInstalled": clmNoOfLicenseFilesInstalled,
       "clmLicenseFileContentsTable": clmLicenseFileContentsTable,
       "clmLicenseFileContentsEntry": clmLicenseFileContentsEntry,
       "clmLicenseFileName": clmLicenseFileName,
       "clmLicenseFileRowNumber": clmLicenseFileRowNumber,
       "clmLicenseFileTimeStamp": clmLicenseFileTimeStamp,
       "clmLicenseFileNoOfRows": clmLicenseFileNoOfRows,
       "clmLicenseFileRowContents": clmLicenseFileRowContents,
       "clmNoOfLicensedFeatures": clmNoOfLicensedFeatures,
       "clmLicenseFeatureUsageTable": clmLicenseFeatureUsageTable,
       "clmLicenseFeatureUsageEntry": clmLicenseFeatureUsageEntry,
       "clmLicenseFeatureName": clmLicenseFeatureName,
       "clmLicenseFlag": clmLicenseFlag,
       "clmNoOfLicenseMaxUsages": clmNoOfLicenseMaxUsages,
       "clmNoOfMissingUsageLicenses": clmNoOfMissingUsageLicenses,
       "clmNoOfLicenseCurrentUsages": clmNoOfLicenseCurrentUsages,
       "clmLicenseExpiryDate": clmLicenseExpiryDate,
       "clmLicenseGracePeriod": clmLicenseGracePeriod,
       "clmLicenseEnabled": clmLicenseEnabled,
       "clmLicenseGracePeriodLeft": clmLicenseGracePeriodLeft,
       "clmLicenseDefaultLicenses": clmLicenseDefaultLicenses,
       "clmFeatureUsageDetailsTable": clmFeatureUsageDetailsTable,
       "clmFeatureUsageDetailsEntry": clmFeatureUsageDetailsEntry,
       "clmLicensedAppIndex": clmLicensedAppIndex,
       "clmLicensedAppName": clmLicensedAppName,
       "clmLicenseViolationWarnFlag": clmLicenseViolationWarnFlag,
       "clmPortLicensingTable": clmPortLicensingTable,
       "clmPortLicensingEntry": clmPortLicensingEntry,
       "clmPortLicensingType": clmPortLicensingType,
       "clmPortLicensingConfig": clmPortLicensingConfig,
       "clmPortLicensingOper": clmPortLicensingOper,
       "clmPortLicCountTable": clmPortLicCountTable,
       "clmPortLicCountEntry": clmPortLicCountEntry,
       "clmPortLicCountMax": clmPortLicCountMax,
       "clmPortLicCountUsed": clmPortLicCountUsed,
       "clmPortLicCountMaxInternal": clmPortLicCountMaxInternal,
       "clmPortLicCountUsedInternal": clmPortLicCountUsedInternal,
       "clmLicenseFeatureStatus": clmLicenseFeatureStatus,
       "clmMaxSslTransactions": clmMaxSslTransactions,
       "clmMaxVirtualizedContext": clmMaxVirtualizedContext,
       "clmModuleBandwidth": clmModuleBandwidth,
       "clmCompressionPerformance": clmCompressionPerformance,
       "clmWebOptimization": clmWebOptimization,
       "ciscoLicenseMgrMIBConform": ciscoLicenseMgrMIBConform,
       "ciscoLicenseMgrCompliances": ciscoLicenseMgrCompliances,
       "ciscoLicenseMgrCompliance": ciscoLicenseMgrCompliance,
       "ciscoLicenseMgrCompliance1": ciscoLicenseMgrCompliance1,
       "ciscoLicenseMgrCompliance2": ciscoLicenseMgrCompliance2,
       "ciscoLicenseMgrCompliance3": ciscoLicenseMgrCompliance3,
       "ciscoLicenseMgrCompliance4": ciscoLicenseMgrCompliance4,
       "ciscoLicenseMgrCompliance5": ciscoLicenseMgrCompliance5,
       "ciscoLicenseMgrGroups": ciscoLicenseMgrGroups,
       "clmLicenseInstallGroup": clmLicenseInstallGroup,
       "clmNoOfInstalledLicensesGroup": clmNoOfInstalledLicensesGroup,
       "clmLicenseInformationGroup": clmLicenseInformationGroup,
       "clmNotificationsEnableGroup": clmNotificationsEnableGroup,
       "clmNotificationGroup": clmNotificationGroup,
       "clmLicenseRequestGroup": clmLicenseRequestGroup,
       "clmLicenseInformationGroup1": clmLicenseInformationGroup1,
       "clmLicenseInformationGroup2": clmLicenseInformationGroup2,
       "clmLicenseInformationGroupSup1": clmLicenseInformationGroupSup1,
       "clmLicenseInformationGroup3": clmLicenseInformationGroup3,
       "clmLicenseInformationGroupSup2": clmLicenseInformationGroupSup2,
       "clmLicenseInformationPortLicGroup": clmLicenseInformationPortLicGroup,
       "clmLicenseFeatureStatusGroup": clmLicenseFeatureStatusGroup,
       "ciscoLicenseMgrMIBNotifs": ciscoLicenseMgrMIBNotifs,
       "ciscoLicenseMgrNotifications": ciscoLicenseMgrNotifications,
       "clmLicenseExpiryNotify": clmLicenseExpiryNotify,
       "clmNoLicenseForFeatureNotify": clmNoLicenseForFeatureNotify,
       "clmLicenseFileMissingNotify": clmLicenseFileMissingNotify,
       "clmLicenseExpiryWarningNotify": clmLicenseExpiryWarningNotify}
)
