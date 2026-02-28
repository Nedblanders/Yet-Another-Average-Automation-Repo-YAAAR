# SNMP MIB module (CISCO-IMAGE-TC) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMAGE-TC.my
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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

ciscoImageTc = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 455)
)
if mibBuilder.loadTexts:
    ciscoImageTc.setRevisions(
        ("2005-01-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoImageTc.setLastUpdated("200501120000Z")
if mibBuilder.loadTexts:
    ciscoImageTc.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoImageTc.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-core-mibs@cisco.com")
if mibBuilder.loadTexts:
    ciscoImageTc.setDescription("This MIB module defines the textual conventions used in the enhanced image MIB. Glossary: Base Image Essential part of the operating system, which forms base functionality on top of which patches can be added. MBI (Minimum bootable image) A small image which contains the smallest possible amount of functionality required to bootstrap and load a full image. This image typically contains the kernel, the file system drivers, and some hardware initialization code. It is executed at boot-up, and initializes just enough to access the rest of the code, and run it. Modular operating system An operating system that exhibits runtime modularity characteristics, such as multiple address spaces, fault isolation between processes, and modularity delivery and replacement of image components. Patch/Package/SMU (software maintenance upgrade) A modular replacement for some piece of on-box content, such as a binary shared object, or a text file. This entity is meant to replace or augment something that is already part of the base image. Composite package Group of packages delivered as a bundle. It is meant to be loaded on MBI. Script A non-binary piece of on-box content, typically a TCL script for use by the TCL interpreter, or some other form of interpreted router content. Installable An installable can be a patch, package, composite package, SMU or script. It is a piece of software which can be loaded on to the base image on a system. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CeImageInstallableStatus(TextualConvention, Integer32):
    status = "current"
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("pendingInstall", 2),
          ("pendingRemoval", 3),
          ("installPendingReload", 4),
          ("removedPendingReload", 5),
          ("installPendingReloadPendingRemoval", 6),
          ("removedPendingReloadPendingInstall", 7),
          ("pruned", 8),
          ("inactive", 9))
    )

    if mibBuilder.loadTexts:
        description = "Current state of the installable : | | install | \\/ +-----------------+ | 'pendingInstall'| +-----------------+ | | activate | \\/ (needs reload) ----------------------- | | | | | \\/ | +----------------------+ | |'installPendingReload'| | +----------------------+ | | \\/ | +--------+ \\/ |'active'| <---------------- +--------+ (reload) | | | | rollback | \\/ +----------------+ |'pendingRemoval'| +----------------+ | | activate | \\/ (needs reload) --------------------- | | | | \\/ \\/ +----------------------+ (removed) |'removedPendingReload'| +----------------------+ | | (reload) | (removed) 'active' Installable is active in the system. It has been activated and currently is running in the system. 'pendingInstall' Installable is installed on the system, but it needs to be activated by issuing activate command before it becomes active on the system. 'pendingRemoval' Rollback command has been issued on the installable to remove it from the system, but it is not yet removed from the system. For the rollback to take effect and remove the installable from the system, it has to be confirmed with activate command. 'installPendingReload' Installable is activated, but is not yet running on the system because system needs a reload to run this installable. On the next reload, it will become 'active'. 'removedPendingReload' The removal of this installable has been committed, but it has not yet taken effect. This typically means that it is pending a reload, so it is not actually removed yet. On the next reload this installable is removed completely from the system. 'installPendingReloadPendingRemoval' Installable is both pending a reload and also pending removal. It means installable has been installed but it needs reload, before reload is done installable is removed. If an activate is done on the installable both the conditions cancel each other and installable will become 'active'. If a reload is done then installable will go into 'pendingReload' state. 'removedPendingReloadPendingInstall' Installable is both pending a reload and also pending install. It means installable has been removed but it needs reload, before reload is done installable is installed again. If an activate is done on the installable both the conditions cancel each other and installable will become 'active'. If a reload is done then installable will go into 'pendingInstall' state. 'pruned' Installable is in pruned state. When a tag is removed from the system and a installable under the tag is not in running state it is put in pruned state. This represents a temporary state and the installable will be removed from the system. 'inactive' Loaded but is not currently active. "


class CeImageInstallableType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("base", 1),
          ("patch", 2),
          ("script", 3),
          ("package", 4),
          ("compositePackage", 5),
          ("softwareMaintenanceUpgrade", 6))
    )

    if mibBuilder.loadTexts:
        description = "The type of software. Modular Operating Systems can have different type of software loaded like base image or minimum bootable image(MBI), a patch, a package or a script. This TC will describe what type of software is loaded. 'base' Base image or minimum bootable image 'patch' Piece of software which can be loaded on to base image, usually to fix bugs in base image 'script' A user written program which can be loaded on the base image, usually to monitor and notify system activities 'package' Piece of software which can be loaded on minimum bootable image, used by some operating systems to provide new features. 'compositePackage' Collection of Packages bundled together 'softwareMaintenanceUpgrade' SMU, Same as Patch used to provide point fixes for bugs. "


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMAGE-TC",
    **{"CeImageInstallableStatus": CeImageInstallableStatus,
       "CeImageInstallableType": CeImageInstallableType,
       "ciscoImageTc": ciscoImageTc}
)
