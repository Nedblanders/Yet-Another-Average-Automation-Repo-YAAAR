# SNMP MIB module (SYSAPPL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\SYSAPPL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:13 2026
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

sysApplMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 54)
)
if mibBuilder.loadTexts:
    sysApplMIB.setRevisions(
        ("2006-01-06 00:00",
         "1997-10-20 00:00")
    )
if mibBuilder.loadTexts:
    sysApplMIB.setLastUpdated("200601060000Z")
if mibBuilder.loadTexts:
    sysApplMIB.setOrganization("IETF Applications MIB Working Group")
if mibBuilder.loadTexts:
    sysApplMIB.setContactInfo("Cheryl Krupczak (Editor, WG Advisor) Postal: Empire Technologies, Inc. 541 Tenth Street NW Suite 169 Atlanta, GA 30318 USA Phone: (770) 384-0184 Email: cheryl@empiretech.com Jon Saperia (WG Chair) Postal: BGS Systems, Inc. One First Avenue Waltham, MA 02254-9111 USA Phone: (617) 891-0000 Email: saperia@networks.bgs.com")
if mibBuilder.loadTexts:
    sysApplMIB.setDescription("The MIB module defines management objects that model applications as collections of executables and files installed and executing on a host system. The MIB presents a system-level view of applications; i.e., objects in this MIB are limited to those attributes that can typically be obtained from the system itself without adding special instrumentation to the applications.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RunState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("running", 1),
          ("runnable", 2),
          ("waiting", 3),
          ("exiting", 4),
          ("other", 5))
    )

    if mibBuilder.loadTexts:
        description = "This TC describes the current execution state of a running application or process. The possible values are: running(1), runnable(2), - waiting for a resource (CPU, etc.) waiting(3), - waiting for an event exiting(4), other(5) - other invalid state"


class LongUtf8String(TextualConvention, OctetString):
    status = "current"
    displayHint = "1024a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 1024),
    )

    if mibBuilder.loadTexts:
        description = "To facilitate internationalization, this TC represents information taken from the ISO/IEC IS 10646-1 character set, encoded as an octet string using the UTF-8 character encoding scheme described in RFC 2044 [10]. For strings in 7-bit US-ASCII, there is no impact since the UTF-8 representation is identical to the US-ASCII encoding."


class Utf8String(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "To facilitate internationalization, this TC represents information taken from the ISO/IEC IS 10646-1 character set, encoded as an octet string using the UTF-8 character encoding scheme described in RFC 2044 [10]. For strings in 7-bit US-ASCII, there is no impact since the UTF-8 representation is identical to the US-ASCII encoding."


# MIB Managed Objects in the order of their OIDs

_SysApplOBJ_ObjectIdentity = ObjectIdentity
sysApplOBJ = _SysApplOBJ_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 1)
)
_SysApplInstalled_ObjectIdentity = ObjectIdentity
sysApplInstalled = _SysApplInstalled_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 1, 1)
)
_SysApplInstallPkgTable_Object = MibTable
sysApplInstallPkgTable = _SysApplInstallPkgTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1)
)
if mibBuilder.loadTexts:
    sysApplInstallPkgTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgTable.setDescription("The table listing the software application packages installed on a host computer. In order to appear in this table, it may be necessary for the application to be installed using some type of software installation mechanism or global registry so that its existence can be detected by the agent implementation.")
_SysApplInstallPkgEntry_Object = MibTableRow
sysApplInstallPkgEntry = _SysApplInstallPkgEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1)
)
sysApplInstallPkgEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplInstallPkgIndex"),
)
if mibBuilder.loadTexts:
    sysApplInstallPkgEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgEntry.setDescription("The logical row describing an installed application package.")


class _SysApplInstallPkgIndex_Type(Unsigned32):
    """Custom type sysApplInstallPkgIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplInstallPkgIndex_Type.__name__ = "Unsigned32"
_SysApplInstallPkgIndex_Object = MibTableColumn
sysApplInstallPkgIndex = _SysApplInstallPkgIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 1),
    _SysApplInstallPkgIndex_Type()
)
sysApplInstallPkgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplInstallPkgIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgIndex.setDescription("An integer used only for indexing purposes. Generally monotonically increasing from 1 as new applications are installed. The value for each installed application must remain constant at least from one re-initialization of the network management entity which implements this MIB module to the next re-initialization. The specific value is meaningful only within a given SNMP entity. A sysApplInstallPkgIndex value must not be re-used until the next agent entity restart in the event the installed application entry is deleted.")
_SysApplInstallPkgManufacturer_Type = Utf8String
_SysApplInstallPkgManufacturer_Object = MibTableColumn
sysApplInstallPkgManufacturer = _SysApplInstallPkgManufacturer_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 2),
    _SysApplInstallPkgManufacturer_Type()
)
sysApplInstallPkgManufacturer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgManufacturer.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgManufacturer.setDescription("The Manufacturer of the software application package.")
_SysApplInstallPkgProductName_Type = Utf8String
_SysApplInstallPkgProductName_Object = MibTableColumn
sysApplInstallPkgProductName = _SysApplInstallPkgProductName_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 3),
    _SysApplInstallPkgProductName_Type()
)
sysApplInstallPkgProductName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgProductName.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgProductName.setDescription("The name assigned to the software application package by the Manufacturer.")
_SysApplInstallPkgVersion_Type = Utf8String
_SysApplInstallPkgVersion_Object = MibTableColumn
sysApplInstallPkgVersion = _SysApplInstallPkgVersion_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 4),
    _SysApplInstallPkgVersion_Type()
)
sysApplInstallPkgVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgVersion.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgVersion.setDescription("The version number assigned to the application package by the manufacturer of the software.")
_SysApplInstallPkgSerialNumber_Type = Utf8String
_SysApplInstallPkgSerialNumber_Object = MibTableColumn
sysApplInstallPkgSerialNumber = _SysApplInstallPkgSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 5),
    _SysApplInstallPkgSerialNumber_Type()
)
sysApplInstallPkgSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgSerialNumber.setDescription("The serial number of the software assigned by the manufacturer.")
_SysApplInstallPkgDate_Type = DateAndTime
_SysApplInstallPkgDate_Object = MibTableColumn
sysApplInstallPkgDate = _SysApplInstallPkgDate_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 6),
    _SysApplInstallPkgDate_Type()
)
sysApplInstallPkgDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgDate.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgDate.setDescription("The date and time this software application was installed on the host.")
_SysApplInstallPkgLocation_Type = LongUtf8String
_SysApplInstallPkgLocation_Object = MibTableColumn
sysApplInstallPkgLocation = _SysApplInstallPkgLocation_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 1, 1, 7),
    _SysApplInstallPkgLocation_Type()
)
sysApplInstallPkgLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallPkgLocation.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallPkgLocation.setDescription("The complete path name where the application package is installed. For example, the value would be '/opt/MyapplDir' if the application package was installed in the /opt/MyapplDir directory.")
_SysApplInstallElmtTable_Object = MibTable
sysApplInstallElmtTable = _SysApplInstallElmtTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2)
)
if mibBuilder.loadTexts:
    sysApplInstallElmtTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtTable.setDescription("This table details the individual application package elements (files and executables) which comprise the applications defined in the sysApplInstallPkg Table. Each entry in this table has an index to the sysApplInstallPkg table to identify the application package of which it is a part. As a result, there may be many entries in this table for each instance in the sysApplInstallPkg Table. Table entries are indexed by sysApplInstallPkgIndex, sysApplInstallElmtIndex to facilitate retrieval of all elements associated with a particular installed application package.")
_SysApplInstallElmtEntry_Object = MibTableRow
sysApplInstallElmtEntry = _SysApplInstallElmtEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1)
)
sysApplInstallElmtEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplInstallPkgIndex"),
    (0, "SYSAPPL-MIB", "sysApplInstallElmtIndex"),
)
if mibBuilder.loadTexts:
    sysApplInstallElmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtEntry.setDescription("The logical row describing an element of an installed application. The element may be an executable or non-executable file.")


class _SysApplInstallElmtIndex_Type(Unsigned32):
    """Custom type sysApplInstallElmtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplInstallElmtIndex_Type.__name__ = "Unsigned32"
_SysApplInstallElmtIndex_Object = MibTableColumn
sysApplInstallElmtIndex = _SysApplInstallElmtIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 1),
    _SysApplInstallElmtIndex_Type()
)
sysApplInstallElmtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplInstallElmtIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtIndex.setDescription("An arbitrary integer used for indexing. The value of this index is unique among all rows in this table that exist or have existed since the last agent restart.")
_SysApplInstallElmtName_Type = Utf8String
_SysApplInstallElmtName_Object = MibTableColumn
sysApplInstallElmtName = _SysApplInstallElmtName_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 2),
    _SysApplInstallElmtName_Type()
)
sysApplInstallElmtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtName.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtName.setDescription("The name of this element which is contained in the application.")


class _SysApplInstallElmtType_Type(Integer32):
    """Custom type sysApplInstallElmtType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("nonexecutable", 2),
          ("operatingSystem", 3),
          ("deviceDriver", 4),
          ("application", 5))
    )


_SysApplInstallElmtType_Type.__name__ = "Integer32"
_SysApplInstallElmtType_Object = MibTableColumn
sysApplInstallElmtType = _SysApplInstallElmtType_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 3),
    _SysApplInstallElmtType_Type()
)
sysApplInstallElmtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtType.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtType.setDescription("The type of element that is part of the installed application.")
_SysApplInstallElmtDate_Type = DateAndTime
_SysApplInstallElmtDate_Object = MibTableColumn
sysApplInstallElmtDate = _SysApplInstallElmtDate_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 4),
    _SysApplInstallElmtDate_Type()
)
sysApplInstallElmtDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtDate.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtDate.setDescription("The date and time that this component was installed on the system.")
_SysApplInstallElmtPath_Type = LongUtf8String
_SysApplInstallElmtPath_Object = MibTableColumn
sysApplInstallElmtPath = _SysApplInstallElmtPath_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 5),
    _SysApplInstallElmtPath_Type()
)
sysApplInstallElmtPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtPath.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtPath.setDescription("The full directory path where this element is installed. For example, the value would be '/opt/EMPuma/bin' for an element installed in the directory '/opt/EMPuma/bin'. Most application packages include information about the elements contained in the package. In addition, elements are typically installed in sub-directories under the package installation directory. In cases where the element path names are not included in the package information itself, the path can usually be determined by a simple search of the sub-directories. If the element is not installed in that location and there is no other information available to the agent implementation, then the path is unknown and null is returned.")
_SysApplInstallElmtSizeHigh_Type = Unsigned32
_SysApplInstallElmtSizeHigh_Object = MibTableColumn
sysApplInstallElmtSizeHigh = _SysApplInstallElmtSizeHigh_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 6),
    _SysApplInstallElmtSizeHigh_Type()
)
sysApplInstallElmtSizeHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtSizeHigh.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtSizeHigh.setDescription("The installed file size in 2^32 byte blocks. This is the size of the file on disk immediately after installation. For example, for a file with a total size of 4,294,967,296 bytes, this variable would have a value of 1; for a file with a total size of 4,294,967,295 bytes this variable would be 0.")
_SysApplInstallElmtSizeLow_Type = Unsigned32
_SysApplInstallElmtSizeLow_Object = MibTableColumn
sysApplInstallElmtSizeLow = _SysApplInstallElmtSizeLow_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 7),
    _SysApplInstallElmtSizeLow_Type()
)
sysApplInstallElmtSizeLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtSizeLow.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtSizeLow.setDescription("The installed file size modulo 2^32 bytes. This is the size of the file on disk immediately after installation. For example, for a file with a total size of 4,294,967,296 bytes this variable would have a value of 0; for a file with a total size of 4,294,967,295 bytes this variable would be 4,294,967,295.")


class _SysApplInstallElmtRole_Type(OctetString):
    """Custom type sysApplInstallElmtRole based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_SysApplInstallElmtRole_Type.__name__ = "OctetString"
_SysApplInstallElmtRole_Object = MibTableColumn
sysApplInstallElmtRole = _SysApplInstallElmtRole_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 8),
    _SysApplInstallElmtRole_Type()
)
sysApplInstallElmtRole.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplInstallElmtRole.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtRole.setDescription("An operator assigned value used in the determination of application status. This value is used by the agent to determine both the mapping of started processes to the initiation of an application, as well as to allow for a determination of application health. The default value, unknown(5), is used when an operator has not yet assigned one of the other values. If unknown(5) is set, bits 1 - 4 have no meaning. The possible values are: executable(0), An application may have one or more executable elements. The rest of the bits have no meaning if the element is not executable. exclusive(1), Only one copy of an exclusive element may be running per invocation of the running application. primary(2), The primary executable. An application can have one, and only one element that is designated as the primary executable. The execution of this element constitutes an invocation of the application. This is used by the agent implementation to determine the initiation of an application. The primary executable must remain running long enough for the agent implementation to detect its presence. required(3), An application may have zero or more required elements. All required elements must be running in order for the application to be judged to be running and healthy. dependent(4), An application may have zero or more dependent elements. Dependent elements may not be running unless required elements are. unknown(5) Default value for the case when an operator has not yet assigned one of the other values. When set, bits 1, 2, 3, and 4 have no meaning. sysApplInstallElmtRole is used by the agent implementation in determining the initiation of an application, the current state of a running application (see sysApplRunCurrentState), when an application invocation is no longer running, and the exit status of a terminated application invocation (see sysApplPastRunExitState).")
_SysApplInstallElmtModifyDate_Type = DateAndTime
_SysApplInstallElmtModifyDate_Object = MibTableColumn
sysApplInstallElmtModifyDate = _SysApplInstallElmtModifyDate_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 9),
    _SysApplInstallElmtModifyDate_Type()
)
sysApplInstallElmtModifyDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtModifyDate.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtModifyDate.setDescription("The date and time that this element was last modified. Modification of the sysApplInstallElmtRole columnar object does NOT constitute a modification of the element itself and should not affect the value of this object.")
_SysApplInstallElmtCurSizeHigh_Type = Unsigned32
_SysApplInstallElmtCurSizeHigh_Object = MibTableColumn
sysApplInstallElmtCurSizeHigh = _SysApplInstallElmtCurSizeHigh_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 10),
    _SysApplInstallElmtCurSizeHigh_Type()
)
sysApplInstallElmtCurSizeHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtCurSizeHigh.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtCurSizeHigh.setDescription("The current file size in 2^32 byte blocks. For example, for a file with a total size of 4,294,967,296 bytes, this variable would have a value of 1; for a file with a total size of 4,294,967,295 bytes this variable would be 0.")
_SysApplInstallElmtCurSizeLow_Type = Unsigned32
_SysApplInstallElmtCurSizeLow_Object = MibTableColumn
sysApplInstallElmtCurSizeLow = _SysApplInstallElmtCurSizeLow_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 1, 2, 1, 11),
    _SysApplInstallElmtCurSizeLow_Type()
)
sysApplInstallElmtCurSizeLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplInstallElmtCurSizeLow.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstallElmtCurSizeLow.setDescription("The current file size modulo 2^32 bytes. For example, for a file with a total size of 4,294,967,296 bytes this variable would have a value of 0; for a file with a total size of 4,294,967,295 bytes this variable would be 4,294,967,295.")
_SysApplRun_ObjectIdentity = ObjectIdentity
sysApplRun = _SysApplRun_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 1, 2)
)
_SysApplRunTable_Object = MibTable
sysApplRunTable = _SysApplRunTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 1)
)
if mibBuilder.loadTexts:
    sysApplRunTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunTable.setDescription("The table describes the applications which are executing on the host. Each time an application is invoked, an entry is created in this table. When an application ends, the entry is removed from this table and a corresponding entry is created in the SysApplPastRunTable. A new entry is created in this table whenever the agent implementation detects a new running process that is an installed application element whose sysApplInstallElmtRole designates it as being the application's primary executable (sysApplInstallElmtRole = primary(2) ). The table is indexed by sysApplInstallPkgIndex, sysApplRunIndex to enable managers to easily locate all invocations of a particular application package.")
_SysApplRunEntry_Object = MibTableRow
sysApplRunEntry = _SysApplRunEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 1, 1)
)
sysApplRunEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplInstallPkgIndex"),
    (0, "SYSAPPL-MIB", "sysApplRunIndex"),
)
if mibBuilder.loadTexts:
    sysApplRunEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunEntry.setDescription("The logical row describing an application which is currently running on this host.")


class _SysApplRunIndex_Type(Unsigned32):
    """Custom type sysApplRunIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplRunIndex_Type.__name__ = "Unsigned32"
_SysApplRunIndex_Object = MibTableColumn
sysApplRunIndex = _SysApplRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 1, 1, 1),
    _SysApplRunIndex_Type()
)
sysApplRunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunIndex.setDescription("Part of the index for this table. An arbitrary integer used only for indexing purposes. Generally monotonically increasing from 1 as new applications are started on the host, it uniquely identifies application invocations. The numbering for this index increases by 1 for each INVOCATION of an application, regardless of which installed application package this entry represents a running instance of. An example of the indexing for a couple of entries is shown below. : sysApplRunStarted.17.14 sysApplRunStarted.17.63 sysApplRunStarted.18.13 : In this example, the agent has observed 12 application invocations when the application represented by entry 18 in the sysApplInstallPkgTable is invoked. The next invocation detected by the agent is an invocation of installed application package 17. Some time later, installed application 17 is invoked a second time. NOTE: this index is not intended to reflect a real-time (wall clock time) ordering of application invocations; it is merely intended to uniquely identify running instances of applications. Although the sysApplInstallPkgIndex is included in the INDEX clause for this table, it serves only to ease searching of this table by installed application and does not contribute to uniquely identifying table entries.")
_SysApplRunStarted_Type = DateAndTime
_SysApplRunStarted_Object = MibTableColumn
sysApplRunStarted = _SysApplRunStarted_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 1, 1, 2),
    _SysApplRunStarted_Type()
)
sysApplRunStarted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplRunStarted.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunStarted.setDescription("The date and time that the application was started.")
_SysApplRunCurrentState_Type = RunState
_SysApplRunCurrentState_Object = MibTableColumn
sysApplRunCurrentState = _SysApplRunCurrentState_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 1, 1, 3),
    _SysApplRunCurrentState_Type()
)
sysApplRunCurrentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplRunCurrentState.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunCurrentState.setDescription("The current state of the running application instance. The possible values are running(1), runnable(2) but waiting for a resource such as CPU, waiting(3) for an event, exiting(4), or other(5). This value is based on an evaluation of the running elements of this application instance (see sysApplElmRunState) and their Roles as defined by sysApplInstallElmtRole. An agent implementation may detect that an application instance is in the process of exiting if one or more of its REQUIRED elements are no longer running. Most agent implementations will wait until a second internal poll has been completed to give the system time to start REQUIRED elements before marking the application instance as exiting.")
_SysApplPastRunTable_Object = MibTable
sysApplPastRunTable = _SysApplPastRunTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2)
)
if mibBuilder.loadTexts:
    sysApplPastRunTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunTable.setDescription("A history of the applications that have previously run on the host computer. An entry's information is moved to this table from the sysApplRunTable when the invoked application represented by the entry ceases to be running. An agent implementation can determine that an application invocation is no longer running by evaluating the running elements of the application instance and their Roles as defined by sysApplInstallElmtRole. Obviously, if there are no running elements for the application instance, then the application invocation is no longer running. If any one of the REQUIRED elements is not running, the application instance may be in the process of exiting. Most agent implementations will wait until a second internal poll has been completed to give the system time to either restart partial failures or to give all elements time to exit. If, after the second poll, there are REQUIRED elements that are not running, then the application instance may be considered by the agent implementation to no longer be running. Entries remain in the sysApplPastRunTable until they are aged out when either the table size reaches a maximum as determined by the sysApplPastRunMaxRows, or when an entry has aged to exceed a time limit as set by sysApplPastRunTblTimeLimit. Entries in this table are indexed by sysApplInstallPkgIndex, sysApplPastRunIndex to facilitate retrieval of all past run invocations of a particular installed application.")
_SysApplPastRunEntry_Object = MibTableRow
sysApplPastRunEntry = _SysApplPastRunEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2, 1)
)
sysApplPastRunEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplInstallPkgIndex"),
    (0, "SYSAPPL-MIB", "sysApplPastRunIndex"),
)
if mibBuilder.loadTexts:
    sysApplPastRunEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunEntry.setDescription("The logical row describing an invocation of an application which was previously run and has terminated. The entry is basically copied from the sysApplRunTable when the application instance terminates. Hence, the entry's value for sysApplPastRunIndex is the same as its value was for sysApplRunIndex.")


class _SysApplPastRunIndex_Type(Unsigned32):
    """Custom type sysApplPastRunIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplPastRunIndex_Type.__name__ = "Unsigned32"
_SysApplPastRunIndex_Object = MibTableColumn
sysApplPastRunIndex = _SysApplPastRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2, 1, 1),
    _SysApplPastRunIndex_Type()
)
sysApplPastRunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplPastRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunIndex.setDescription("Part of the index for this table. An integer matching the value of the removed sysApplRunIndex corresponding to this row.")
_SysApplPastRunStarted_Type = DateAndTime
_SysApplPastRunStarted_Object = MibTableColumn
sysApplPastRunStarted = _SysApplPastRunStarted_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2, 1, 2),
    _SysApplPastRunStarted_Type()
)
sysApplPastRunStarted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplPastRunStarted.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunStarted.setDescription("The date and time that the application was started.")


class _SysApplPastRunExitState_Type(Integer32):
    """Custom type sysApplPastRunExitState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("complete", 1),
          ("failed", 2),
          ("other", 3))
    )


_SysApplPastRunExitState_Type.__name__ = "Integer32"
_SysApplPastRunExitState_Object = MibTableColumn
sysApplPastRunExitState = _SysApplPastRunExitState_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2, 1, 3),
    _SysApplPastRunExitState_Type()
)
sysApplPastRunExitState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplPastRunExitState.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunExitState.setDescription("The state of the application instance when it terminated. This value is based on an evaluation of the running elements of an application and their Roles as defined by sysApplInstallElmtRole. An application instance is said to have exited in a COMPLETE state and its entry is removed from the sysApplRunTable and added to the sysApplPastRunTable when the agent detects that ALL elements of an application invocation are no longer running. Most agent implementations will wait until a second internal poll has been completed to give the system time to either restart partial failures or to give all elements time to exit. A failed state occurs if, after the second poll, any elements continue to run but one or more of the REQUIRED elements are no longer running. All other combinations MUST be defined as OTHER.")
_SysApplPastRunTimeEnded_Type = DateAndTime
_SysApplPastRunTimeEnded_Object = MibTableColumn
sysApplPastRunTimeEnded = _SysApplPastRunTimeEnded_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 2, 1, 4),
    _SysApplPastRunTimeEnded_Type()
)
sysApplPastRunTimeEnded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplPastRunTimeEnded.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunTimeEnded.setDescription("The DateAndTime the application instance was determined to be no longer running.")
_SysApplElmtRunTable_Object = MibTable
sysApplElmtRunTable = _SysApplElmtRunTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3)
)
if mibBuilder.loadTexts:
    sysApplElmtRunTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunTable.setDescription("The table describes the processes which are currently executing on the host system. Each entry represents a running process and is associated with the invoked application of which that process is a part, if possible. This table contains an entry for every process currently running on the system, regardless of whether its 'parent' application can be determined. So, for example, processes like 'ps' and 'grep' will have entries though they are not associated with an installed application package. Because a running application may involve more than one executable, it is possible to have multiple entries in this table for each application. Entries are removed from this table when the process terminates. The table is indexed by sysApplElmtRunInstallPkg, sysApplElmtRunInvocID, and sysApplElmtRunIndex to facilitate the retrieval of all running elements of a particular invoked application which has been installed on the system.")
_SysApplElmtRunEntry_Object = MibTableRow
sysApplElmtRunEntry = _SysApplElmtRunEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1)
)
sysApplElmtRunEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplElmtRunInstallPkg"),
    (0, "SYSAPPL-MIB", "sysApplElmtRunInvocID"),
    (0, "SYSAPPL-MIB", "sysApplElmtRunIndex"),
)
if mibBuilder.loadTexts:
    sysApplElmtRunEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunEntry.setDescription("The logical row describing a process currently running on this host. When possible, the entry is associated with the invoked application of which it is a part.")


class _SysApplElmtRunInstallPkg_Type(Unsigned32):
    """Custom type sysApplElmtRunInstallPkg based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtRunInstallPkg_Type.__name__ = "Unsigned32"
_SysApplElmtRunInstallPkg_Object = MibTableColumn
sysApplElmtRunInstallPkg = _SysApplElmtRunInstallPkg_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 1),
    _SysApplElmtRunInstallPkg_Type()
)
sysApplElmtRunInstallPkg.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplElmtRunInstallPkg.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunInstallPkg.setDescription("Part of the index for this table, this value identifies the installed software package for the application of which this process is a part. Provided that the process's 'parent' application can be determined, the value of this object is the same value as the sysApplInstallPkgIndex for the entry in the sysApplInstallPkgTable that corresponds to the installed application of which this process is a part. If, however, the 'parent' application cannot be determined, (for example the process is not part of a particular installed application), the value for this object is then '0', signifying that this process cannot be related back to an application, and in turn, an installed software package.")


class _SysApplElmtRunInvocID_Type(Unsigned32):
    """Custom type sysApplElmtRunInvocID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtRunInvocID_Type.__name__ = "Unsigned32"
_SysApplElmtRunInvocID_Object = MibTableColumn
sysApplElmtRunInvocID = _SysApplElmtRunInvocID_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 2),
    _SysApplElmtRunInvocID_Type()
)
sysApplElmtRunInvocID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplElmtRunInvocID.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunInvocID.setDescription("Part of the index for this table, this value identifies the invocation of an application of which this process is a part. Provided that the 'parent' application can be determined, the value of this object is the same value as the sysApplRunIndex for the corresponding application invocation in the sysApplRunTable. If, however, the 'parent' application cannot be determined, the value for this object is then '0', signifying that this process cannot be related back to an invocation of an application in the sysApplRunTable.")


class _SysApplElmtRunIndex_Type(Unsigned32):
    """Custom type sysApplElmtRunIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtRunIndex_Type.__name__ = "Unsigned32"
_SysApplElmtRunIndex_Object = MibTableColumn
sysApplElmtRunIndex = _SysApplElmtRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 3),
    _SysApplElmtRunIndex_Type()
)
sysApplElmtRunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplElmtRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunIndex.setDescription("Part of the index for this table. A unique value for each process running on the host. Wherever possible, this should be the system's native, unique identification number.")


class _SysApplElmtRunInstallID_Type(Unsigned32):
    """Custom type sysApplElmtRunInstallID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtRunInstallID_Type.__name__ = "Unsigned32"
_SysApplElmtRunInstallID_Object = MibTableColumn
sysApplElmtRunInstallID = _SysApplElmtRunInstallID_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 4),
    _SysApplElmtRunInstallID_Type()
)
sysApplElmtRunInstallID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunInstallID.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunInstallID.setDescription("The index into the sysApplInstallElmtTable. The value of this object is the same value as the sysApplInstallElmtIndex for the application element of which this entry represents a running instance. If this process cannot be associated with an installed executable, the value should be '0'.")
_SysApplElmtRunTimeStarted_Type = DateAndTime
_SysApplElmtRunTimeStarted_Object = MibTableColumn
sysApplElmtRunTimeStarted = _SysApplElmtRunTimeStarted_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 5),
    _SysApplElmtRunTimeStarted_Type()
)
sysApplElmtRunTimeStarted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunTimeStarted.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunTimeStarted.setDescription("The time the process was started.")
_SysApplElmtRunState_Type = RunState
_SysApplElmtRunState_Object = MibTableColumn
sysApplElmtRunState = _SysApplElmtRunState_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 6),
    _SysApplElmtRunState_Type()
)
sysApplElmtRunState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunState.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunState.setDescription("The current state of the running process. The possible values are running(1), runnable(2) but waiting for a resource such as CPU, waiting(3) for an event, exiting(4), or other(5).")
_SysApplElmtRunName_Type = LongUtf8String
_SysApplElmtRunName_Object = MibTableColumn
sysApplElmtRunName = _SysApplElmtRunName_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 7),
    _SysApplElmtRunName_Type()
)
sysApplElmtRunName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunName.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunName.setDescription("The full path and filename of the process. For example, '/opt/MYYpkg/bin/myyproc' would be returned for process 'myyproc' whose execution path is '/opt/MYYpkg/bin/myyproc'.")
_SysApplElmtRunParameters_Type = Utf8String
_SysApplElmtRunParameters_Object = MibTableColumn
sysApplElmtRunParameters = _SysApplElmtRunParameters_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 8),
    _SysApplElmtRunParameters_Type()
)
sysApplElmtRunParameters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunParameters.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunParameters.setDescription("The starting parameters for the process.")
_SysApplElmtRunCPU_Type = TimeTicks
_SysApplElmtRunCPU_Object = MibTableColumn
sysApplElmtRunCPU = _SysApplElmtRunCPU_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 9),
    _SysApplElmtRunCPU_Type()
)
sysApplElmtRunCPU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunCPU.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunCPU.setDescription("The number of centi-seconds of the total system's CPU resources consumed by this process. Note that on a multi-processor system, this value may have been incremented by more than one centi-second in one centi-second of real (wall clock) time.")
_SysApplElmtRunMemory_Type = Gauge32
_SysApplElmtRunMemory_Object = MibTableColumn
sysApplElmtRunMemory = _SysApplElmtRunMemory_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 10),
    _SysApplElmtRunMemory_Type()
)
sysApplElmtRunMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunMemory.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunMemory.setUnits("Kbytes")
if mibBuilder.loadTexts:
    sysApplElmtRunMemory.setDescription("The total amount of real system memory measured in Kbytes currently allocated to this process.")
_SysApplElmtRunNumFiles_Type = Gauge32
_SysApplElmtRunNumFiles_Object = MibTableColumn
sysApplElmtRunNumFiles = _SysApplElmtRunNumFiles_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 11),
    _SysApplElmtRunNumFiles_Type()
)
sysApplElmtRunNumFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunNumFiles.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunNumFiles.setDescription("The number of regular files currently open by the process. Transport connections (sockets) should NOT be included in the calculation of this value, nor should operating system specific special file types.")
_SysApplElmtRunUser_Type = Utf8String
_SysApplElmtRunUser_Object = MibTableColumn
sysApplElmtRunUser = _SysApplElmtRunUser_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 3, 1, 12),
    _SysApplElmtRunUser_Type()
)
sysApplElmtRunUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtRunUser.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtRunUser.setDescription("The process owner's login name (e.g. root).")
_SysApplElmtPastRunTable_Object = MibTable
sysApplElmtPastRunTable = _SysApplElmtPastRunTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4)
)
if mibBuilder.loadTexts:
    sysApplElmtPastRunTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunTable.setDescription("The table describes the processes which have previously executed on the host system as part of an application. Each entry represents a process which has previously executed and is associated with the invoked application of which it was a part. Because an invoked application may involve more than one executable, it is possible to have multiple entries in this table for each application invocation. Entries are added to this table when the corresponding process in the sysApplElmtRun Table terminates. Entries remain in this table until they are aged out when either the number of entries in the table reaches a maximum as determined by sysApplElmtPastRunMaxRows, or when an entry has aged to exceed a time limit as set by sysApplElmtPastRunTblTimeLimit. When aging out entries, the oldest entry, as determined by the value of sysApplElmtPastRunTimeEnded, will be removed first. The table is indexed by sysApplInstallPkgIndex (from the sysApplInstallPkgTable), sysApplElmtPastRunInvocID, and sysApplElmtPastRunIndex to make it easy to locate all previously executed processes of a particular invoked application that has been installed on the system.")
_SysApplElmtPastRunEntry_Object = MibTableRow
sysApplElmtPastRunEntry = _SysApplElmtPastRunEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1)
)
sysApplElmtPastRunEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplInstallPkgIndex"),
    (0, "SYSAPPL-MIB", "sysApplElmtPastRunInvocID"),
    (0, "SYSAPPL-MIB", "sysApplElmtPastRunIndex"),
)
if mibBuilder.loadTexts:
    sysApplElmtPastRunEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunEntry.setDescription("The logical row describing a process which was previously executed on this host as part of an installed application. The entry is basically copied from the sysApplElmtRunTable when the process terminates. Hence, the entry's value for sysApplElmtPastRunIndex is the same as its value was for sysApplElmtRunIndex. Note carefully: only those processes which could be associated with an identified application are included in this table.")


class _SysApplElmtPastRunInvocID_Type(Unsigned32):
    """Custom type sysApplElmtPastRunInvocID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplElmtPastRunInvocID_Type.__name__ = "Unsigned32"
_SysApplElmtPastRunInvocID_Object = MibTableColumn
sysApplElmtPastRunInvocID = _SysApplElmtPastRunInvocID_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 1),
    _SysApplElmtPastRunInvocID_Type()
)
sysApplElmtPastRunInvocID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplElmtPastRunInvocID.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunInvocID.setDescription("Part of the index for this table, this value identifies the invocation of an application of which the process represented by this entry was a part. The value of this object is the same value as the sysApplRunIndex for the corresponding application invocation in the sysApplRunTable. If the invoked application as a whole has terminated, it will be the same as the sysApplPastRunIndex.")


class _SysApplElmtPastRunIndex_Type(Unsigned32):
    """Custom type sysApplElmtPastRunIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtPastRunIndex_Type.__name__ = "Unsigned32"
_SysApplElmtPastRunIndex_Object = MibTableColumn
sysApplElmtPastRunIndex = _SysApplElmtPastRunIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 2),
    _SysApplElmtPastRunIndex_Type()
)
sysApplElmtPastRunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplElmtPastRunIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunIndex.setDescription("Part of the index for this table. An integer assigned by the agent equal to the corresponding sysApplElmtRunIndex which was removed from the sysApplElmtRunTable and moved to this table when the element terminated. Note: entries in this table are indexed by sysApplElmtPastRunInvocID, sysApplElmtPastRunIndex. The possibility exists, though unlikely, of a collision occurring by a new entry which was run by the same invoked application (InvocID), and was assigned the same process identification number (ElmtRunIndex) as an element which was previously run by the same invoked application. Should this situation occur, the new entry replaces the old entry. See Section: 'Implementation Issues - sysApplElmtPastRunTable Entry Collisions' for the conditions that would have to occur in order for a collision to occur.")


class _SysApplElmtPastRunInstallID_Type(Unsigned32):
    """Custom type sysApplElmtPastRunInstallID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_SysApplElmtPastRunInstallID_Type.__name__ = "Unsigned32"
_SysApplElmtPastRunInstallID_Object = MibTableColumn
sysApplElmtPastRunInstallID = _SysApplElmtPastRunInstallID_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 3),
    _SysApplElmtPastRunInstallID_Type()
)
sysApplElmtPastRunInstallID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunInstallID.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunInstallID.setDescription("The index into the installed element table. The value of this object is the same value as the sysApplInstallElmtIndex for the application element of which this entry represents a previously executed process.")
_SysApplElmtPastRunTimeStarted_Type = DateAndTime
_SysApplElmtPastRunTimeStarted_Object = MibTableColumn
sysApplElmtPastRunTimeStarted = _SysApplElmtPastRunTimeStarted_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 4),
    _SysApplElmtPastRunTimeStarted_Type()
)
sysApplElmtPastRunTimeStarted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunTimeStarted.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunTimeStarted.setDescription("The time the process was started.")
_SysApplElmtPastRunTimeEnded_Type = DateAndTime
_SysApplElmtPastRunTimeEnded_Object = MibTableColumn
sysApplElmtPastRunTimeEnded = _SysApplElmtPastRunTimeEnded_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 5),
    _SysApplElmtPastRunTimeEnded_Type()
)
sysApplElmtPastRunTimeEnded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunTimeEnded.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunTimeEnded.setDescription("The time the process ended.")
_SysApplElmtPastRunName_Type = LongUtf8String
_SysApplElmtPastRunName_Object = MibTableColumn
sysApplElmtPastRunName = _SysApplElmtPastRunName_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 6),
    _SysApplElmtPastRunName_Type()
)
sysApplElmtPastRunName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunName.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunName.setDescription("The full path and filename of the process. For example, '/opt/MYYpkg/bin/myyproc' would be returned for process 'myyproc' whose execution path was '/opt/MYYpkg/bin/myyproc'.")
_SysApplElmtPastRunParameters_Type = Utf8String
_SysApplElmtPastRunParameters_Object = MibTableColumn
sysApplElmtPastRunParameters = _SysApplElmtPastRunParameters_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 7),
    _SysApplElmtPastRunParameters_Type()
)
sysApplElmtPastRunParameters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunParameters.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunParameters.setDescription("The starting parameters for the process.")
_SysApplElmtPastRunCPU_Type = TimeTicks
_SysApplElmtPastRunCPU_Object = MibTableColumn
sysApplElmtPastRunCPU = _SysApplElmtPastRunCPU_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 8),
    _SysApplElmtPastRunCPU_Type()
)
sysApplElmtPastRunCPU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunCPU.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunCPU.setDescription("The last known number of centi-seconds of the total system's CPU resources consumed by this process. Note that on a multi-processor system, this value may increment by more than one centi-second in one centi-second of real (wall clock) time.")


class _SysApplElmtPastRunMemory_Type(Unsigned32):
    """Custom type sysApplElmtPastRunMemory based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtPastRunMemory_Type.__name__ = "Unsigned32"
_SysApplElmtPastRunMemory_Object = MibTableColumn
sysApplElmtPastRunMemory = _SysApplElmtPastRunMemory_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 9),
    _SysApplElmtPastRunMemory_Type()
)
sysApplElmtPastRunMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunMemory.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunMemory.setUnits("Kbytes")
if mibBuilder.loadTexts:
    sysApplElmtPastRunMemory.setDescription("The last known total amount of real system memory measured in Kbytes allocated to this process before it terminated.")


class _SysApplElmtPastRunNumFiles_Type(Unsigned32):
    """Custom type sysApplElmtPastRunNumFiles based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElmtPastRunNumFiles_Type.__name__ = "Unsigned32"
_SysApplElmtPastRunNumFiles_Object = MibTableColumn
sysApplElmtPastRunNumFiles = _SysApplElmtPastRunNumFiles_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 10),
    _SysApplElmtPastRunNumFiles_Type()
)
sysApplElmtPastRunNumFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunNumFiles.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunNumFiles.setDescription("The last known number of files open by the process before it terminated. Transport connections (sockets) should NOT be included in the calculation of this value.")
_SysApplElmtPastRunUser_Type = Utf8String
_SysApplElmtPastRunUser_Object = MibTableColumn
sysApplElmtPastRunUser = _SysApplElmtPastRunUser_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 4, 1, 11),
    _SysApplElmtPastRunUser_Type()
)
sysApplElmtPastRunUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElmtPastRunUser.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElmtPastRunUser.setDescription("The process owner's login name (e.g. root).")


class _SysApplPastRunMaxRows_Type(Unsigned32):
    """Custom type sysApplPastRunMaxRows based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplPastRunMaxRows_Type.__name__ = "Unsigned32"
_SysApplPastRunMaxRows_Object = MibScalar
sysApplPastRunMaxRows = _SysApplPastRunMaxRows_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 5),
    _SysApplPastRunMaxRows_Type()
)
sysApplPastRunMaxRows.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplPastRunMaxRows.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunMaxRows.setDescription("The maximum number of entries allowed in the sysApplPastRunTable. Once the number of rows in the sysApplPastRunTable reaches this value, the management subsystem will remove the oldest entry in the table to make room for the new entry to be added. Entries will be removed on the basis of oldest sysApplPastRunTimeEnded value first. This object may be used to control the amount of system resources that can used for sysApplPastRunTable entries. A conforming implementation should attempt to support the default value, however, a lesser value may be necessary due to implementation-dependent issues and resource availability.")
_SysApplPastRunTableRemItems_Type = Counter32
_SysApplPastRunTableRemItems_Object = MibScalar
sysApplPastRunTableRemItems = _SysApplPastRunTableRemItems_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 6),
    _SysApplPastRunTableRemItems_Type()
)
sysApplPastRunTableRemItems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplPastRunTableRemItems.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunTableRemItems.setDescription("A counter of the number of entries removed from the sysApplPastRunTable because of table size limitations as set in sysApplPastRunMaxRows. This counter is the number of entries the management subsystem has had to remove in order to make room for new entries (so as not to exceed the limit set by sysApplPastRunMaxRows) since the last initialization of the management subsystem.")


class _SysApplPastRunTblTimeLimit_Type(Unsigned32):
    """Custom type sysApplPastRunTblTimeLimit based on Unsigned32"""
    defaultValue = 7200

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplPastRunTblTimeLimit_Type.__name__ = "Unsigned32"
_SysApplPastRunTblTimeLimit_Object = MibScalar
sysApplPastRunTblTimeLimit = _SysApplPastRunTblTimeLimit_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 7),
    _SysApplPastRunTblTimeLimit_Type()
)
sysApplPastRunTblTimeLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplPastRunTblTimeLimit.setStatus("current")
if mibBuilder.loadTexts:
    sysApplPastRunTblTimeLimit.setUnits("seconds")
if mibBuilder.loadTexts:
    sysApplPastRunTblTimeLimit.setDescription("The maximum time in seconds which an entry in the sysApplPastRunTable may exist before it is removed. Any entry that is older than this value will be removed (aged out) from the table. Note that an entry may be aged out prior to reaching this time limit if it is the oldest entry in the table and must be removed to make space for a new entry so as to not exceed sysApplPastRunMaxRows.")


class _SysApplElemPastRunMaxRows_Type(Unsigned32):
    """Custom type sysApplElemPastRunMaxRows based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElemPastRunMaxRows_Type.__name__ = "Unsigned32"
_SysApplElemPastRunMaxRows_Object = MibScalar
sysApplElemPastRunMaxRows = _SysApplElemPastRunMaxRows_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 8),
    _SysApplElemPastRunMaxRows_Type()
)
sysApplElemPastRunMaxRows.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplElemPastRunMaxRows.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElemPastRunMaxRows.setDescription("The maximum number of entries allowed in the sysApplElmtPastRunTable. Once the number of rows in the sysApplElmtPastRunTable reaches this value, the management subsystem will remove the oldest entry to make room for the new entry to be added. Entries will be removed on the basis of oldest sysApplElmtPastRunTimeEnded value first. This object may be used to control the amount of system resources that can used for sysApplElemPastRunTable entries. A conforming implementation should attempt to support the default value, however, a lesser value may be necessary due to implementation-dependent issues and resource availability.")
_SysApplElemPastRunTableRemItems_Type = Counter32
_SysApplElemPastRunTableRemItems_Object = MibScalar
sysApplElemPastRunTableRemItems = _SysApplElemPastRunTableRemItems_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 9),
    _SysApplElemPastRunTableRemItems_Type()
)
sysApplElemPastRunTableRemItems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplElemPastRunTableRemItems.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElemPastRunTableRemItems.setDescription("A counter of the number of entries removed from the sysApplElemPastRunTable because of table size limitations as set in sysApplElemPastRunMaxRows. This counter is the number of entries the management subsystem has had to remove in order to make room for new entries (so as not to exceed the limit set by sysApplElemPastRunMaxRows) since the last initialization of the management subsystem.")


class _SysApplElemPastRunTblTimeLimit_Type(Unsigned32):
    """Custom type sysApplElemPastRunTblTimeLimit based on Unsigned32"""
    defaultValue = 7200

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplElemPastRunTblTimeLimit_Type.__name__ = "Unsigned32"
_SysApplElemPastRunTblTimeLimit_Object = MibScalar
sysApplElemPastRunTblTimeLimit = _SysApplElemPastRunTblTimeLimit_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 10),
    _SysApplElemPastRunTblTimeLimit_Type()
)
sysApplElemPastRunTblTimeLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplElemPastRunTblTimeLimit.setStatus("current")
if mibBuilder.loadTexts:
    sysApplElemPastRunTblTimeLimit.setUnits("seconds")
if mibBuilder.loadTexts:
    sysApplElemPastRunTblTimeLimit.setDescription("The maximum time in seconds which an entry in the sysApplElemPastRunTable may exist before it is removed. Any entry that is older than this value will be removed (aged out) from the table. Note that an entry may be aged out prior to reaching this time limit if it is the oldest entry in the table and must be removed to make space for a new entry so as to not exceed sysApplElemPastRunMaxRows.")


class _SysApplAgentPollInterval_Type(Unsigned32):
    """Custom type sysApplAgentPollInterval based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplAgentPollInterval_Type.__name__ = "Unsigned32"
_SysApplAgentPollInterval_Object = MibScalar
sysApplAgentPollInterval = _SysApplAgentPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 2, 11),
    _SysApplAgentPollInterval_Type()
)
sysApplAgentPollInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysApplAgentPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    sysApplAgentPollInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    sysApplAgentPollInterval.setDescription("The minimum interval in seconds that the management subsystem implementing this MIB will poll the status of the managed resources. Because of the non-trivial effort involved in polling the managed resources, and because the method for obtaining the status of the managed resources is implementation-dependent, a conformant implementation may chose a lower bound greater than 0. A value of 0 indicates that there is no delay in the passing of information from the managed resources to the agent.")
_SysApplMap_ObjectIdentity = ObjectIdentity
sysApplMap = _SysApplMap_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 1, 3)
)
_SysApplMapTable_Object = MibTable
sysApplMapTable = _SysApplMapTable_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 3, 1)
)
if mibBuilder.loadTexts:
    sysApplMapTable.setStatus("current")
if mibBuilder.loadTexts:
    sysApplMapTable.setDescription("The sole purpose of this table is to provide a 'backwards' mapping so that, given a known sysApplElmtRunIndex (process identification number), the corresponding invoked application (sysApplRunIndex), installed element (sysApplInstallElmtIndex), and installed application package (sysApplInstallPkgIndex) can be quickly determined. This table will contain one entry for each process that is currently executing on the system. It is expected that management applications will use this mapping table by doing a 'GetNext' operation with the known process ID number (sysApplElmtRunIndex) as the partial instance identifier. Assuming that there is an entry for the process, the result should return a single columnar value, the sysApplMapInstallPkgIndex, with the sysApplElmtRunIndex, sysApplRunIndex, and sysApplInstallElmtIndex contained in the instance identifier for the returned MIB object value. NOTE: if the process can not be associated back to an invoked application installed on the system, then the value returned for the columnar value sysApplMapInstallPkgIndex will be '0' and the instance portion of the object-identifier will be the process ID number (sysApplElmtRunIndex) followed by 0.0.")
_SysApplMapEntry_Object = MibTableRow
sysApplMapEntry = _SysApplMapEntry_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 3, 1, 1)
)
sysApplMapEntry.setIndexNames(
    (0, "SYSAPPL-MIB", "sysApplElmtRunIndex"),
    (0, "SYSAPPL-MIB", "sysApplElmtRunInvocID"),
    (0, "SYSAPPL-MIB", "sysApplMapInstallElmtIndex"),
)
if mibBuilder.loadTexts:
    sysApplMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    sysApplMapEntry.setDescription("A logical row representing a process currently running on the system. This entry provides the index mapping from process identifier, back to the invoked application, installed element, and finally, the installed application package. The entry includes only one accessible columnar object, the sysApplMapInstallPkgIndex, but the invoked application and installed element can be determined from the instance identifier since they form part of the index clause.")


class _SysApplMapInstallElmtIndex_Type(Unsigned32):
    """Custom type sysApplMapInstallElmtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplMapInstallElmtIndex_Type.__name__ = "Unsigned32"
_SysApplMapInstallElmtIndex_Object = MibTableColumn
sysApplMapInstallElmtIndex = _SysApplMapInstallElmtIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 3, 1, 1, 1),
    _SysApplMapInstallElmtIndex_Type()
)
sysApplMapInstallElmtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sysApplMapInstallElmtIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplMapInstallElmtIndex.setDescription("The index into the sysApplInstallElmtTable. The value of this object is the same value as the sysApplInstallElmtIndex for the application element of which this entry represents a running instance. If this process cannot be associated to an installed executable, the value should be '0'.")


class _SysApplMapInstallPkgIndex_Type(Unsigned32):
    """Custom type sysApplMapInstallPkgIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SysApplMapInstallPkgIndex_Type.__name__ = "Unsigned32"
_SysApplMapInstallPkgIndex_Object = MibTableColumn
sysApplMapInstallPkgIndex = _SysApplMapInstallPkgIndex_Object(
    (1, 3, 6, 1, 2, 1, 54, 1, 3, 1, 1, 2),
    _SysApplMapInstallPkgIndex_Type()
)
sysApplMapInstallPkgIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysApplMapInstallPkgIndex.setStatus("current")
if mibBuilder.loadTexts:
    sysApplMapInstallPkgIndex.setDescription("The value of this object identifies the installed software package for the application of which this process is a part. Provided that the process's 'parent' application can be determined, the value of this object is the same value as the sysApplInstallPkgIndex for the entry in the sysApplInstallPkgTable that corresponds to the installed application of which this process is a part. If, however, the 'parent' application cannot be determined, (for example the process is not part of a particular installed application), the value for this object is then '0', signifying that this process cannot be related back to an application, and in turn, an installed software package.")
_SysApplNotifications_ObjectIdentity = ObjectIdentity
sysApplNotifications = _SysApplNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 2)
)
_SysApplConformance_ObjectIdentity = ObjectIdentity
sysApplConformance = _SysApplConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 3)
)
_SysApplMIBCompliances_ObjectIdentity = ObjectIdentity
sysApplMIBCompliances = _SysApplMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 3, 1)
)
_SysApplMIBGroups_ObjectIdentity = ObjectIdentity
sysApplMIBGroups = _SysApplMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 54, 3, 2)
)

# Managed Objects groups

sysApplInstalledGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 54, 3, 2, 1)
)
sysApplInstalledGroup.setObjects(
      *(("SYSAPPL-MIB", "sysApplInstallPkgManufacturer"),
        ("SYSAPPL-MIB", "sysApplInstallPkgProductName"),
        ("SYSAPPL-MIB", "sysApplInstallPkgVersion"),
        ("SYSAPPL-MIB", "sysApplInstallPkgSerialNumber"),
        ("SYSAPPL-MIB", "sysApplInstallPkgDate"),
        ("SYSAPPL-MIB", "sysApplInstallPkgLocation"),
        ("SYSAPPL-MIB", "sysApplInstallElmtName"),
        ("SYSAPPL-MIB", "sysApplInstallElmtType"),
        ("SYSAPPL-MIB", "sysApplInstallElmtDate"),
        ("SYSAPPL-MIB", "sysApplInstallElmtPath"),
        ("SYSAPPL-MIB", "sysApplInstallElmtSizeHigh"),
        ("SYSAPPL-MIB", "sysApplInstallElmtSizeLow"),
        ("SYSAPPL-MIB", "sysApplInstallElmtRole"),
        ("SYSAPPL-MIB", "sysApplInstallElmtModifyDate"),
        ("SYSAPPL-MIB", "sysApplInstallElmtCurSizeHigh"),
        ("SYSAPPL-MIB", "sysApplInstallElmtCurSizeLow"))
)
if mibBuilder.loadTexts:
    sysApplInstalledGroup.setStatus("current")
if mibBuilder.loadTexts:
    sysApplInstalledGroup.setDescription("The system application installed group contains information about applications and their constituent components which have been installed on the host system.")

sysApplRunGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 54, 3, 2, 2)
)
sysApplRunGroup.setObjects(
      *(("SYSAPPL-MIB", "sysApplRunStarted"),
        ("SYSAPPL-MIB", "sysApplRunCurrentState"),
        ("SYSAPPL-MIB", "sysApplPastRunStarted"),
        ("SYSAPPL-MIB", "sysApplPastRunExitState"),
        ("SYSAPPL-MIB", "sysApplPastRunTimeEnded"),
        ("SYSAPPL-MIB", "sysApplElmtRunInstallID"),
        ("SYSAPPL-MIB", "sysApplElmtRunTimeStarted"),
        ("SYSAPPL-MIB", "sysApplElmtRunState"),
        ("SYSAPPL-MIB", "sysApplElmtRunName"),
        ("SYSAPPL-MIB", "sysApplElmtRunParameters"),
        ("SYSAPPL-MIB", "sysApplElmtRunCPU"),
        ("SYSAPPL-MIB", "sysApplElmtRunMemory"),
        ("SYSAPPL-MIB", "sysApplElmtRunNumFiles"),
        ("SYSAPPL-MIB", "sysApplElmtRunUser"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunInstallID"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunTimeStarted"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunTimeEnded"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunName"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunParameters"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunCPU"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunMemory"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunNumFiles"),
        ("SYSAPPL-MIB", "sysApplElmtPastRunUser"),
        ("SYSAPPL-MIB", "sysApplPastRunMaxRows"),
        ("SYSAPPL-MIB", "sysApplPastRunTableRemItems"),
        ("SYSAPPL-MIB", "sysApplPastRunTblTimeLimit"),
        ("SYSAPPL-MIB", "sysApplElemPastRunMaxRows"),
        ("SYSAPPL-MIB", "sysApplElemPastRunTableRemItems"),
        ("SYSAPPL-MIB", "sysApplElemPastRunTblTimeLimit"),
        ("SYSAPPL-MIB", "sysApplAgentPollInterval"))
)
if mibBuilder.loadTexts:
    sysApplRunGroup.setStatus("current")
if mibBuilder.loadTexts:
    sysApplRunGroup.setDescription("The system application run group contains information about applications and associated elements which have run or are currently running on the host system.")

sysApplMapGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 54, 3, 2, 3)
)
sysApplMapGroup.setObjects(
    ("SYSAPPL-MIB", "sysApplMapInstallPkgIndex")
)
if mibBuilder.loadTexts:
    sysApplMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    sysApplMapGroup.setDescription("The Map Group contains a single table, sysApplMapTable, that provides a backwards mapping for determining the invoked application, installed element, and installed application package given a known process identification number.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

sysApplMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 54, 3, 1, 1)
)
sysApplMIBCompliance.setObjects(
      *(("SYSAPPL-MIB", "sysApplInstalledGroup"),
        ("SYSAPPL-MIB", "sysApplRunGroup"),
        ("SYSAPPL-MIB", "sysApplMapGroup"))
)
if mibBuilder.loadTexts:
    sysApplMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sysApplMIBCompliance.setDescription("Describes the requirements for conformance to the System Application MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "SYSAPPL-MIB",
    **{"RunState": RunState,
       "LongUtf8String": LongUtf8String,
       "Utf8String": Utf8String,
       "sysApplMIB": sysApplMIB,
       "sysApplOBJ": sysApplOBJ,
       "sysApplInstalled": sysApplInstalled,
       "sysApplInstallPkgTable": sysApplInstallPkgTable,
       "sysApplInstallPkgEntry": sysApplInstallPkgEntry,
       "sysApplInstallPkgIndex": sysApplInstallPkgIndex,
       "sysApplInstallPkgManufacturer": sysApplInstallPkgManufacturer,
       "sysApplInstallPkgProductName": sysApplInstallPkgProductName,
       "sysApplInstallPkgVersion": sysApplInstallPkgVersion,
       "sysApplInstallPkgSerialNumber": sysApplInstallPkgSerialNumber,
       "sysApplInstallPkgDate": sysApplInstallPkgDate,
       "sysApplInstallPkgLocation": sysApplInstallPkgLocation,
       "sysApplInstallElmtTable": sysApplInstallElmtTable,
       "sysApplInstallElmtEntry": sysApplInstallElmtEntry,
       "sysApplInstallElmtIndex": sysApplInstallElmtIndex,
       "sysApplInstallElmtName": sysApplInstallElmtName,
       "sysApplInstallElmtType": sysApplInstallElmtType,
       "sysApplInstallElmtDate": sysApplInstallElmtDate,
       "sysApplInstallElmtPath": sysApplInstallElmtPath,
       "sysApplInstallElmtSizeHigh": sysApplInstallElmtSizeHigh,
       "sysApplInstallElmtSizeLow": sysApplInstallElmtSizeLow,
       "sysApplInstallElmtRole": sysApplInstallElmtRole,
       "sysApplInstallElmtModifyDate": sysApplInstallElmtModifyDate,
       "sysApplInstallElmtCurSizeHigh": sysApplInstallElmtCurSizeHigh,
       "sysApplInstallElmtCurSizeLow": sysApplInstallElmtCurSizeLow,
       "sysApplRun": sysApplRun,
       "sysApplRunTable": sysApplRunTable,
       "sysApplRunEntry": sysApplRunEntry,
       "sysApplRunIndex": sysApplRunIndex,
       "sysApplRunStarted": sysApplRunStarted,
       "sysApplRunCurrentState": sysApplRunCurrentState,
       "sysApplPastRunTable": sysApplPastRunTable,
       "sysApplPastRunEntry": sysApplPastRunEntry,
       "sysApplPastRunIndex": sysApplPastRunIndex,
       "sysApplPastRunStarted": sysApplPastRunStarted,
       "sysApplPastRunExitState": sysApplPastRunExitState,
       "sysApplPastRunTimeEnded": sysApplPastRunTimeEnded,
       "sysApplElmtRunTable": sysApplElmtRunTable,
       "sysApplElmtRunEntry": sysApplElmtRunEntry,
       "sysApplElmtRunInstallPkg": sysApplElmtRunInstallPkg,
       "sysApplElmtRunInvocID": sysApplElmtRunInvocID,
       "sysApplElmtRunIndex": sysApplElmtRunIndex,
       "sysApplElmtRunInstallID": sysApplElmtRunInstallID,
       "sysApplElmtRunTimeStarted": sysApplElmtRunTimeStarted,
       "sysApplElmtRunState": sysApplElmtRunState,
       "sysApplElmtRunName": sysApplElmtRunName,
       "sysApplElmtRunParameters": sysApplElmtRunParameters,
       "sysApplElmtRunCPU": sysApplElmtRunCPU,
       "sysApplElmtRunMemory": sysApplElmtRunMemory,
       "sysApplElmtRunNumFiles": sysApplElmtRunNumFiles,
       "sysApplElmtRunUser": sysApplElmtRunUser,
       "sysApplElmtPastRunTable": sysApplElmtPastRunTable,
       "sysApplElmtPastRunEntry": sysApplElmtPastRunEntry,
       "sysApplElmtPastRunInvocID": sysApplElmtPastRunInvocID,
       "sysApplElmtPastRunIndex": sysApplElmtPastRunIndex,
       "sysApplElmtPastRunInstallID": sysApplElmtPastRunInstallID,
       "sysApplElmtPastRunTimeStarted": sysApplElmtPastRunTimeStarted,
       "sysApplElmtPastRunTimeEnded": sysApplElmtPastRunTimeEnded,
       "sysApplElmtPastRunName": sysApplElmtPastRunName,
       "sysApplElmtPastRunParameters": sysApplElmtPastRunParameters,
       "sysApplElmtPastRunCPU": sysApplElmtPastRunCPU,
       "sysApplElmtPastRunMemory": sysApplElmtPastRunMemory,
       "sysApplElmtPastRunNumFiles": sysApplElmtPastRunNumFiles,
       "sysApplElmtPastRunUser": sysApplElmtPastRunUser,
       "sysApplPastRunMaxRows": sysApplPastRunMaxRows,
       "sysApplPastRunTableRemItems": sysApplPastRunTableRemItems,
       "sysApplPastRunTblTimeLimit": sysApplPastRunTblTimeLimit,
       "sysApplElemPastRunMaxRows": sysApplElemPastRunMaxRows,
       "sysApplElemPastRunTableRemItems": sysApplElemPastRunTableRemItems,
       "sysApplElemPastRunTblTimeLimit": sysApplElemPastRunTblTimeLimit,
       "sysApplAgentPollInterval": sysApplAgentPollInterval,
       "sysApplMap": sysApplMap,
       "sysApplMapTable": sysApplMapTable,
       "sysApplMapEntry": sysApplMapEntry,
       "sysApplMapInstallElmtIndex": sysApplMapInstallElmtIndex,
       "sysApplMapInstallPkgIndex": sysApplMapInstallPkgIndex,
       "sysApplNotifications": sysApplNotifications,
       "sysApplConformance": sysApplConformance,
       "sysApplMIBCompliances": sysApplMIBCompliances,
       "sysApplMIBCompliance": sysApplMIBCompliance,
       "sysApplMIBGroups": sysApplMIBGroups,
       "sysApplInstalledGroup": sysApplInstalledGroup,
       "sysApplRunGroup": sysApplRunGroup,
       "sysApplMapGroup": sysApplMapGroup}
)
