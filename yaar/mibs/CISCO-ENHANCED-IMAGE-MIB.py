# SNMP MIB module (CISCO-ENHANCED-IMAGE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENHANCED-IMAGE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:33 2026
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

(CeImageInstallableStatus,
 CeImageInstallableType) = mibBuilder.importSymbols(
    "CISCO-IMAGE-TC",
    "CeImageInstallableStatus",
    "CeImageInstallableType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEnhancedImageMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249)
)
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIB.setRevisions(
        ("2005-01-06 00:00",
         "2002-02-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIB.setLastUpdated("200501060000Z")
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-core-mibs@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIB.setDescription("This MIB provides information about images running on the system. It has been extended to be useful for modular operating systems. The image table provides information about currently running image on the system. A modular operating system image consists of base image and all the installables loaded on the base image. A base image can be obtained from ceImageTable and all the installables installed on this image can be obtained using ceImageInstallableTable. Glossary: Base Image Essential part of the operating system, which forms base functionality on top of which patches can be added. MBI (Minimum bootable image) A small image which contains the smallest possible amount of functionality required to bootstrap and load a full image. This image typically contains the kernel, the file system drivers, and some hardware initialization code. It is executed at boot-up, and initializes just enough to access the rest of the code, and run it. Modular operating system An operating system that exhibits runtime modularity characteristics, such as multiple address spaces, fault isolation between processes, and modularity delivery and replacement of image components. Patch/Package/SMU (software maintenance upgrade) A modular replacement for some piece of on-box content, such as a binary shared object, or a text file. This entity is meant to replace or augment something that is already part of the base image. Composite package Group of packages delivered as a bundle. It is meant to be loaded on MBI. Script A non-binary piece of on-box content, typically a TCL script for use by the TCL interpreter, or some other form of interpreted router content. Installable An installable can be a patch, package, composite package, SMU or script. It is a piece of software which can be loaded on to the base image on a system. Location This term is used in this MIB to represent path where operating system image is located. It is the way of describing where on the file system the installed software is located. Modular operating system image consists of base image and installables loaded on this base image. Tag Tag is a virtual label placed by user that indicates a point deemed to be stable. It can be used to rollback to a system after an install that negatively impacted the functionality of the system. It gives points in system where user can go back to, to remove installables installed after that point of time. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class MediaType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ram", 1),
          ("rom", 2),
          ("other", 3))
    )

    if mibBuilder.loadTexts:
        description = "This TC describes the media type on which the image is loaded and is running from. This is not the secondary storage device from which the image is loaded. The storage device from which the image is loaded is part of the image name (ceImageName)."


# MIB Managed Objects in the order of their OIDs

_CiscoEnhancedImageMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEnhancedImageMIBObjects = _CiscoEnhancedImageMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1)
)
_CeImage_ObjectIdentity = ObjectIdentity
ceImage = _CeImage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1)
)
_CeImageTable_Object = MibTable
ceImageTable = _CeImageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ceImageTable.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTable.setDescription("This table provides information describing the executing image. For modular operating systems this table provides base image or MBI. ")
_CeImageEntry_Object = MibTableRow
ceImageEntry = _CeImageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1)
)
ceImageEntry.setIndexNames(
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageIndex"),
)
if mibBuilder.loadTexts:
    ceImageEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceImageEntry.setDescription("An image characteristic entry.")
_CeImageIndex_Type = PhysicalIndex
_CeImageIndex_Object = MibTableColumn
ceImageIndex = _CeImageIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 1),
    _CeImageIndex_Type()
)
ceImageIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceImageIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceImageIndex.setDescription("The entPhysicalIndex from the ENTITY-MIB of the physical entity that runs this OS image.")
_CeImageName_Type = SnmpAdminString
_CeImageName_Object = MibTableColumn
ceImageName = _CeImageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 2),
    _CeImageName_Type()
)
ceImageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageName.setStatus("current")
if mibBuilder.loadTexts:
    ceImageName.setDescription("Name of the running OS image. This will also include the path from where the image is loaded. For example, flash:c3640-is-mz.")
_CeImageFamily_Type = SnmpAdminString
_CeImageFamily_Object = MibTableColumn
ceImageFamily = _CeImageFamily_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 3),
    _CeImageFamily_Type()
)
ceImageFamily.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageFamily.setStatus("current")
if mibBuilder.loadTexts:
    ceImageFamily.setDescription("Family of the running OS image. The image family indicates the platform for which the image is built. Examples of image families - are C3640, C7200 etc.")
_CeImageFeature_Type = SnmpAdminString
_CeImageFeature_Object = MibTableColumn
ceImageFeature = _CeImageFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 4),
    _CeImageFeature_Type()
)
ceImageFeature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageFeature.setStatus("current")
if mibBuilder.loadTexts:
    ceImageFeature.setDescription("Feature set supported on this image. Examples of feature set are - ENTERPRISE, PROVIDER etc.")
_CeImageVersion_Type = SnmpAdminString
_CeImageVersion_Object = MibTableColumn
ceImageVersion = _CeImageVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 5),
    _CeImageVersion_Type()
)
ceImageVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageVersion.setStatus("current")
if mibBuilder.loadTexts:
    ceImageVersion.setDescription("Version of the running OS image.")
_CeImageMedia_Type = MediaType
_CeImageMedia_Object = MibTableColumn
ceImageMedia = _CeImageMedia_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 6),
    _CeImageMedia_Type()
)
ceImageMedia.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageMedia.setStatus("current")
if mibBuilder.loadTexts:
    ceImageMedia.setDescription("Media on which the image represented by this entry is running.")
_CeImageDescription_Type = SnmpAdminString
_CeImageDescription_Object = MibTableColumn
ceImageDescription = _CeImageDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 1, 1, 1, 7),
    _CeImageDescription_Type()
)
ceImageDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageDescription.setStatus("current")
if mibBuilder.loadTexts:
    ceImageDescription.setDescription("Description of running OS image.")
_CeImageInstallable_ObjectIdentity = ObjectIdentity
ceImageInstallable = _CeImageInstallable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2)
)
_CeImageLocationTable_Object = MibTable
ceImageLocationTable = _CeImageLocationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ceImageLocationTable.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocationTable.setDescription("This table is applicable to modular operating systems. A location describes where on the file system the installed software is placed. This table consists of list of all locations along with status of image at that location. ceImageLocationRunningStatus will be true only for the location from where system is currently operational. The agent may add entries to this table when a new image is installed on the system. The agent may delete entries from this table when an image has been removed from the system. ")
_CeImageLocationEntry_Object = MibTableRow
ceImageLocationEntry = _CeImageLocationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 1, 1)
)
ceImageLocationEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageLocationIndex"),
)
if mibBuilder.loadTexts:
    ceImageLocationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocationEntry.setDescription("Each entry provides location of an image, status of the image.")
_CeImageLocationIndex_Type = Unsigned32
_CeImageLocationIndex_Object = MibTableColumn
ceImageLocationIndex = _CeImageLocationIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 1, 1, 1),
    _CeImageLocationIndex_Type()
)
ceImageLocationIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceImageLocationIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocationIndex.setDescription("An integer that uniquely identifies a location. It is allocated by the system and is unique per location.")
_CeImageLocation_Type = SnmpAdminString
_CeImageLocation_Object = MibTableColumn
ceImageLocation = _CeImageLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 1, 1, 2),
    _CeImageLocation_Type()
)
ceImageLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageLocation.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocation.setDescription("Location where the operating system is installed on the system. This is path specifying the directory where installables can be found.")
_CeImageLocationRunningStatus_Type = TruthValue
_CeImageLocationRunningStatus_Object = MibTableColumn
ceImageLocationRunningStatus = _CeImageLocationRunningStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 1, 1, 3),
    _CeImageLocationRunningStatus_Type()
)
ceImageLocationRunningStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageLocationRunningStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocationRunningStatus.setDescription("This object will have value of true if the image from this location is currently running on the system. For example status will be 'true' for the location disk0:/sys, if the system currently has image installed from this location.")
_CeImageInstallableTable_Object = MibTable
ceImageInstallableTable = _CeImageInstallableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ceImageInstallableTable.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableTable.setDescription("This table specifies a list of software installables installed on the system. This table will be applicable to operating systems which support installables. A modular operating system can consist of base image or MBI and installables. The value of ceImageLocationIndex can be used as index to retrieve installables installed at a particular location. Every image will have a table of installables. Entries are added in this table when an installable is installed on the image. Entries are deleted from this table when installables are removed or rolled back from the image. ")
_CeImageInstallableEntry_Object = MibTableRow
ceImageInstallableEntry = _CeImageInstallableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1)
)
ceImageInstallableEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageLocationIndex"),
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableIndex"),
)
if mibBuilder.loadTexts:
    ceImageInstallableEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableEntry.setDescription("Each entry provides information about the installed software.")
_CeImageInstallableIndex_Type = Unsigned32
_CeImageInstallableIndex_Object = MibTableColumn
ceImageInstallableIndex = _CeImageInstallableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 1),
    _CeImageInstallableIndex_Type()
)
ceImageInstallableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceImageInstallableIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableIndex.setDescription("An integer that uniquely identifies an installable. It is allocated by the system and is unique per an installable entry.")
_CeImageInstallableType_Type = CeImageInstallableType
_CeImageInstallableType_Object = MibTableColumn
ceImageInstallableType = _CeImageInstallableType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 2),
    _CeImageInstallableType_Type()
)
ceImageInstallableType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ceImageInstallableType.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableType.setDescription("The type of the software package.")
_CeImageInstallableName_Type = SnmpAdminString
_CeImageInstallableName_Object = MibTableColumn
ceImageInstallableName = _CeImageInstallableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 3),
    _CeImageInstallableName_Type()
)
ceImageInstallableName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ceImageInstallableName.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableName.setDescription("The name of the installable.")
_CeImageInstallableStatus_Type = CeImageInstallableStatus
_CeImageInstallableStatus_Object = MibTableColumn
ceImageInstallableStatus = _CeImageInstallableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 4),
    _CeImageInstallableStatus_Type()
)
ceImageInstallableStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ceImageInstallableStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableStatus.setDescription("The status of the software installable.")
_CeImageInstallableMajorVerNumber_Type = Unsigned32
_CeImageInstallableMajorVerNumber_Object = MibTableColumn
ceImageInstallableMajorVerNumber = _CeImageInstallableMajorVerNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 5),
    _CeImageInstallableMajorVerNumber_Type()
)
ceImageInstallableMajorVerNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageInstallableMajorVerNumber.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableMajorVerNumber.setDescription("Major version number of the software installable. Version is represented as major.minor.maintaince For example, 12 will be major number for version 12.3(18.1)S")
_CeImageInstallableMinorVerNumber_Type = Unsigned32
_CeImageInstallableMinorVerNumber_Object = MibTableColumn
ceImageInstallableMinorVerNumber = _CeImageInstallableMinorVerNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 6),
    _CeImageInstallableMinorVerNumber_Type()
)
ceImageInstallableMinorVerNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageInstallableMinorVerNumber.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableMinorVerNumber.setDescription("Minor version number of the software installable. For example, minor number for the version 12.3(18.1)S is 3.")
_CeImageInstallableRevisionVerNum_Type = SnmpAdminString
_CeImageInstallableRevisionVerNum_Object = MibTableColumn
ceImageInstallableRevisionVerNum = _CeImageInstallableRevisionVerNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 7),
    _CeImageInstallableRevisionVerNum_Type()
)
ceImageInstallableRevisionVerNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageInstallableRevisionVerNum.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableRevisionVerNum.setDescription("Maintenance version string of the software installable. This string represents incremental change in the image over the minor release number. For example, revision number for the version 12.3(18.1)S is (18.1)S. ")
_CeImageInstallableDate_Type = DateAndTime
_CeImageInstallableDate_Object = MibTableColumn
ceImageInstallableDate = _CeImageInstallableDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 8),
    _CeImageInstallableDate_Type()
)
ceImageInstallableDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageInstallableDate.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableDate.setDescription("Date and time software was installed on the system.")
_CeImageInstallableRowStatus_Type = RowStatus
_CeImageInstallableRowStatus_Object = MibTableColumn
ceImageInstallableRowStatus = _CeImageInstallableRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 2, 2, 1, 9),
    _CeImageInstallableRowStatus_Type()
)
ceImageInstallableRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ceImageInstallableRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableRowStatus.setDescription("The status of this conceptual row. This object is used to manage creation, and deletion of rows in this table. When the row is active, installablestatus object may be modified to activate the installable. ")
_CeImageTags_ObjectIdentity = ObjectIdentity
ceImageTags = _CeImageTags_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3)
)
_CeImageTagTable_Object = MibTable
ceImageTagTable = _CeImageTagTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ceImageTagTable.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagTable.setDescription("A tag is a virtual label placed by user that indicates a point deemed to be stable. It can be used to rollback to a system after an install that negatively impacts the functionality of the system. It gives point in system where user can go back to, to remove installables installed after that point of time. When a tag is placed on an image an entry appears in this table. An entry is removed from this table when tag is removed from the system. The value of ceImageLocationIndex is used as index to get all the tags that are placed on the image at this location. ")
_CeImageTagEntry_Object = MibTableRow
ceImageTagEntry = _CeImageTagEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1, 1)
)
ceImageTagEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageLocationIndex"),
    (0, "CISCO-ENHANCED-IMAGE-MIB", "ceImageTagName"),
)
if mibBuilder.loadTexts:
    ceImageTagEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagEntry.setDescription("Each entry consists of information about a committed tag. ")
_CeImageTagName_Type = SnmpAdminString
_CeImageTagName_Object = MibTableColumn
ceImageTagName = _CeImageTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1, 1, 1),
    _CeImageTagName_Type()
)
ceImageTagName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceImageTagName.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagName.setDescription("The name of the tag.")
_CeImageTagListofInstIndex_Type = SnmpAdminString
_CeImageTagListofInstIndex_Object = MibTableColumn
ceImageTagListofInstIndex = _CeImageTagListofInstIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1, 1, 2),
    _CeImageTagListofInstIndex_Type()
)
ceImageTagListofInstIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageTagListofInstIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagListofInstIndex.setDescription("List of all the installables which are committed using this tag. Installables are represented using installable index and each index is saperated by a space.")
_CeImageTagDate_Type = DateAndTime
_CeImageTagDate_Object = MibTableColumn
ceImageTagDate = _CeImageTagDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1, 1, 3),
    _CeImageTagDate_Type()
)
ceImageTagDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceImageTagDate.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagDate.setDescription("Date and time this tag was committed.")
_CeImageTagRowStatus_Type = RowStatus
_CeImageTagRowStatus_Object = MibTableColumn
ceImageTagRowStatus = _CeImageTagRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 1, 3, 1, 1, 4),
    _CeImageTagRowStatus_Type()
)
ceImageTagRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ceImageTagRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagRowStatus.setDescription("The status of this conceptual row. This object is used to manage creation, and deletion of rows in this table. ")
_CiscoEnhancedImageMIBConformance_ObjectIdentity = ObjectIdentity
ciscoEnhancedImageMIBConformance = _CiscoEnhancedImageMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3)
)
_CiscoEnhancedImageMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEnhancedImageMIBCompliances = _CiscoEnhancedImageMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 1)
)
_CiscoEnhancedImageMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEnhancedImageMIBGroups = _CiscoEnhancedImageMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 2)
)

# Managed Objects groups

ciscoEnhancedImageMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 2, 1)
)
ciscoEnhancedImageMIBGroup.setObjects(
      *(("CISCO-ENHANCED-IMAGE-MIB", "ceImageName"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageFamily"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageFeature"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageVersion"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageMedia"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageDescription"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIBGroup.setDescription("A collection of objects providing OS image characteristics.")

ceImageLocationMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 2, 2)
)
ceImageLocationMIBGroup.setObjects(
      *(("CISCO-ENHANCED-IMAGE-MIB", "ceImageLocation"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageLocationRunningStatus"))
)
if mibBuilder.loadTexts:
    ceImageLocationMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceImageLocationMIBGroup.setDescription("A collection of objects providing information about location of Installable Images on the system.")

ceImageInstallableMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 2, 3)
)
ceImageInstallableMIBGroup.setObjects(
      *(("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableType"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableName"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableStatus"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableMajorVerNumber"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableMinorVerNumber"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableRevisionVerNum"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableDate"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableRowStatus"))
)
if mibBuilder.loadTexts:
    ceImageInstallableMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceImageInstallableMIBGroup.setDescription("A collection of objects providing Operating system image and installables.")

ceImageTagMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 2, 4)
)
ceImageTagMIBGroup.setObjects(
      *(("CISCO-ENHANCED-IMAGE-MIB", "ceImageTagListofInstIndex"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageTagDate"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageTagRowStatus"))
)
if mibBuilder.loadTexts:
    ceImageTagMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceImageTagMIBGroup.setDescription("A collection of objects providing information about tags committed to the operating system image")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoEnhancedImageMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 1, 1)
)
ciscoEnhancedImageMIBCompliance.setObjects(
    ("CISCO-ENHANCED-IMAGE-MIB", "ciscoEnhancedImageMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedImageMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ENHANCED-IMAGE-MIB.")

ceImageMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 249, 3, 1, 2)
)
ceImageMIBComplianceRev1.setObjects(
      *(("CISCO-ENHANCED-IMAGE-MIB", "ciscoEnhancedImageMIBGroup"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageLocationMIBGroup"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageInstallableMIBGroup"),
        ("CISCO-ENHANCED-IMAGE-MIB", "ceImageTagMIBGroup"))
)
if mibBuilder.loadTexts:
    ceImageMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceImageMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-ENHANCED-IMAGE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENHANCED-IMAGE-MIB",
    **{"MediaType": MediaType,
       "ciscoEnhancedImageMIB": ciscoEnhancedImageMIB,
       "ciscoEnhancedImageMIBObjects": ciscoEnhancedImageMIBObjects,
       "ceImage": ceImage,
       "ceImageTable": ceImageTable,
       "ceImageEntry": ceImageEntry,
       "ceImageIndex": ceImageIndex,
       "ceImageName": ceImageName,
       "ceImageFamily": ceImageFamily,
       "ceImageFeature": ceImageFeature,
       "ceImageVersion": ceImageVersion,
       "ceImageMedia": ceImageMedia,
       "ceImageDescription": ceImageDescription,
       "ceImageInstallable": ceImageInstallable,
       "ceImageLocationTable": ceImageLocationTable,
       "ceImageLocationEntry": ceImageLocationEntry,
       "ceImageLocationIndex": ceImageLocationIndex,
       "ceImageLocation": ceImageLocation,
       "ceImageLocationRunningStatus": ceImageLocationRunningStatus,
       "ceImageInstallableTable": ceImageInstallableTable,
       "ceImageInstallableEntry": ceImageInstallableEntry,
       "ceImageInstallableIndex": ceImageInstallableIndex,
       "ceImageInstallableType": ceImageInstallableType,
       "ceImageInstallableName": ceImageInstallableName,
       "ceImageInstallableStatus": ceImageInstallableStatus,
       "ceImageInstallableMajorVerNumber": ceImageInstallableMajorVerNumber,
       "ceImageInstallableMinorVerNumber": ceImageInstallableMinorVerNumber,
       "ceImageInstallableRevisionVerNum": ceImageInstallableRevisionVerNum,
       "ceImageInstallableDate": ceImageInstallableDate,
       "ceImageInstallableRowStatus": ceImageInstallableRowStatus,
       "ceImageTags": ceImageTags,
       "ceImageTagTable": ceImageTagTable,
       "ceImageTagEntry": ceImageTagEntry,
       "ceImageTagName": ceImageTagName,
       "ceImageTagListofInstIndex": ceImageTagListofInstIndex,
       "ceImageTagDate": ceImageTagDate,
       "ceImageTagRowStatus": ceImageTagRowStatus,
       "ciscoEnhancedImageMIBConformance": ciscoEnhancedImageMIBConformance,
       "ciscoEnhancedImageMIBCompliances": ciscoEnhancedImageMIBCompliances,
       "ciscoEnhancedImageMIBCompliance": ciscoEnhancedImageMIBCompliance,
       "ceImageMIBComplianceRev1": ceImageMIBComplianceRev1,
       "ciscoEnhancedImageMIBGroups": ciscoEnhancedImageMIBGroups,
       "ciscoEnhancedImageMIBGroup": ciscoEnhancedImageMIBGroup,
       "ceImageLocationMIBGroup": ceImageLocationMIBGroup,
       "ceImageInstallableMIBGroup": ceImageInstallableMIBGroup,
       "ceImageTagMIBGroup": ceImageTagMIBGroup}
)
